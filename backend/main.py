from fastapi import FastAPI, Query, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from backend.database import driver


app = FastAPI(
    title="SkillGraph API",
    description="Career recommendation API powered by CognoDB",
    version="1.0.0"
)


# --------------------------------------------------
# CORS
# --------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --------------------------------------------------
# HOME
# --------------------------------------------------

@app.get("/")
def home():
    return {
        "message": "SkillGraph API is running"
    }


# --------------------------------------------------
# DATABASE TEST
# --------------------------------------------------

@app.get("/api/test-db")
def test_database():

    try:

        with driver.session() as session:

            result = session.run("""
                RETURN "CognoDB connection works!" AS message
            """)

            record = result.single()

            return {
                "message": record["message"]
            }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Database error: {str(error)}"
        )


# --------------------------------------------------
# JOB MATCHING
# --------------------------------------------------

@app.get("/api/jobs/match")
def get_job_matches(
    person: str = Query(...)
):

    query = """
    MATCH (p:Person {name: $name})

    MATCH (j:Job)
    MATCH (j)-[:REQUIRES]->(required:Skill)

    WITH
        p,
        j,
        collect(DISTINCT required) AS required_skills

    UNWIND required_skills AS required

    OPTIONAL MATCH (p)-[:HAS_SKILL]->(matched:Skill)
    WHERE matched.name = required.name

    WITH
        j,
        required_skills,
        collect(DISTINCT matched.name) AS matched_skills

    MATCH (c:Company)-[:OFFERS]->(j)

    WITH
        j,
        c,
        matched_skills,
        size(required_skills) AS required_count,
        size(matched_skills) AS matched_count

    WITH
        j,
        c,
        matched_skills,
        required_count,
        matched_count,
        CASE
            WHEN required_count > 0
            THEN round(
                100.0 * matched_count / required_count
            )
            ELSE 0
        END AS match_percentage

    RETURN
        j.title AS job,
        c.name AS company,
        matched_skills,
        required_count,
        matched_count,
        match_percentage

    ORDER BY
        match_percentage DESC,
        job ASC
    """

    try:

        with driver.session() as session:

            result = session.run(
                query,
                name=person
            )

            jobs = []

            for record in result:

                jobs.append({
                    "job": record["job"],
                    "company": record["company"],
                    "matched_skills": record["matched_skills"],
                    "required_count": record["required_count"],
                    "matched_count": record["matched_count"],
                    "match_percentage": record["match_percentage"]
                })

            return {
                "person": person,
                "results": jobs
            }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Job matching failed: {str(error)}"
        )


# --------------------------------------------------
# SKILL GAP
# --------------------------------------------------

@app.get("/api/jobs/{job}/skill-gap")
def get_skill_gap(
    job: str,
    person: str = Query(...)
):

    query = """
    MATCH (p:Person {name: $person})
    MATCH (j:Job {title: $job})

    MATCH (j)-[:REQUIRES]->(required:Skill)

    OPTIONAL MATCH (p)-[:HAS_SKILL]->(owned:Skill)

    WITH
        collect(DISTINCT required.name) AS required_skills,
        collect(DISTINCT owned.name) AS owned_skills

    RETURN
        required_skills,
        owned_skills
    """

    try:

        with driver.session() as session:

            result = session.run(
                query,
                person=person,
                job=job
            )

            record = result.single()

            if not record:

                raise HTTPException(
                    status_code=404,
                    detail="Person or job not found."
                )

            required_skills = set(
                record["required_skills"]
            )

            owned_skills = set(
                skill
                for skill in record["owned_skills"]
                if skill is not None
            )

            matched_skills = (
                required_skills & owned_skills
            )

            missing_skills = (
                required_skills - owned_skills
            )

            return {
                "person": person,
                "job": job,
                "required_skills": sorted(
                    required_skills
                ),
                "owned_skills": sorted(
                    owned_skills
                ),
                "matched_skills": sorted(
                    matched_skills
                ),
                "missing_skills": sorted(
                    missing_skills
                )
            }

    except HTTPException:
        raise

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Skill gap calculation failed: {str(error)}"
        )


# --------------------------------------------------
# COURSES FOR SKILL
# --------------------------------------------------

@app.get("/api/skills/{skill}/courses")
def get_courses_for_skill(
    skill: str
):

    query = """
    MATCH (c:Course)-[:TEACHES]->(
        s:Skill {name: $skill}
    )

    RETURN
        c.title AS course,
        c.platform AS platform,
        c.level AS level

    ORDER BY course
    """

    try:

        with driver.session() as session:

            result = session.run(
                query,
                skill=skill
            )

            courses = []

            for record in result:

                courses.append({
                    "course": record["course"],
                    "platform": record["platform"],
                    "level": record["level"]
                })

            return {
                "skill": skill,
                "courses": courses
            }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Course lookup failed: {str(error)}"
        )


# --------------------------------------------------
# GRAPH
# --------------------------------------------------

@app.get("/api/graph")
def get_graph(
    person: str = Query(...)
):

    query = """
    MATCH (p:Person {name: $person})

    MATCH path =
        (p)-[:HAS_SKILL]->(s:Skill)
        <-[:REQUIRES]-(j:Job)
        <-[:OFFERS]-(c:Company)

    RETURN path
    """

    try:

        with driver.session() as session:

            result = session.run(
                query,
                person=person
            )

            nodes = {}
            edges = {}

            for record in result:

                path = record["path"]

                # ------------------------------
                # Nodes
                # ------------------------------

                for node in path.nodes:

                    node_id = str(node.id)

                    if node_id not in nodes:

                        label = (
                            node.get("name")
                            or node.get("title")
                            or node_id
                        )

                        node_type = (
                            list(node.labels)[0]
                            if node.labels
                            else "Unknown"
                        )

                        nodes[node_id] = {
                            "id": node_id,
                            "label": label,
                            "type": node_type
                        }

                # ------------------------------
                # Relationships
                # ------------------------------

                for relationship in path.relationships:

                    edge_id = str(
                        relationship.id
                    )

                    if edge_id not in edges:

                        edges[edge_id] = {
                            "id": edge_id,
                            "source": str(
                                relationship.start_node.id
                            ),
                            "target": str(
                                relationship.end_node.id
                            ),
                            "type": relationship.type
                        }

            return {
                "nodes": list(nodes.values()),
                "edges": list(edges.values())
            }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Graph loading failed: {str(error)}"
        )


# --------------------------------------------------
# SHUTDOWN
# --------------------------------------------------

@app.on_event("shutdown")
def shutdown():

    driver.close()