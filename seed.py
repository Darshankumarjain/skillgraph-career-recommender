import os

from dotenv import load_dotenv
from neo4j import GraphDatabase

load_dotenv()

URI = os.getenv("COGNODB_URI")
USERNAME = os.getenv("COGNODB_USERNAME")
PASSWORD = os.getenv("COGNODB_PASSWORD")

driver = GraphDatabase.driver(
    URI,
    auth=(USERNAME, PASSWORD)
)

def seed_people(session):
    people = [
        ("Darshan", "India"),
        ("Ananya", "India"),
        ("Rahul", "India"),
    ]

    for name, location in people:
        session.run(
            """
            MERGE (p:Person {name: $name})
            SET p.location = $location
            """,
            name=name,
            location=location,
        )

def seed_skills(session):
    skills = [
        ("Python", "Programming"),
        ("JavaScript", "Programming"),
        ("React", "Frontend"),
        ("SQL", "Database"),
        ("Machine Learning", "AI/ML"),
        ("Docker", "DevOps"),
        ("Java", "Programming"),
        ("Node.js", "Backend"),
    ]

    for name, category in skills:
        session.run(
            """
            MERGE (s:Skill {name: $name})
            SET s.category = $category
            """,
            name=name,
            category=category,
        )

def seed_jobs(session):
    jobs = [
        ("AI Engineer", "Fresher", "Hyderabad"),
        ("ML Engineer", "Fresher", "Bangalore"),
        ("Backend Developer", "Fresher", "Hyderabad"),
        ("Frontend Developer", "Fresher", "Bangalore"),
        ("Data Analyst", "Fresher", "Hyderabad"),
    ]

    for title, level, location in jobs:
        session.run(
            """
            MERGE (j:Job {title: $title})
            SET j.experience_level = $level,
                j.location = $location
            """,
            title=title,
            level=level,
            location=location,
        )

def seed_companies(session):
    companies = [
        ("Google", "Technology", "Hyderabad"),
        ("Microsoft", "Technology", "Bangalore"),
        ("Amazon", "E-commerce", "Hyderabad"),
        ("Infosys", "IT Services", "Bangalore"),
    ]

    for name, industry, location in companies:
        session.run(
            """
            MERGE (c:Company {name: $name})
            SET c.industry = $industry,
                c.location = $location
            """,
            name=name,
            industry=industry,
            location=location,
        )

def seed_courses(session):
    courses = [
        ("Python Fundamentals", "Coursera", "Beginner"),
        ("Machine Learning Basics", "Coursera", "Beginner"),
        ("SQL for Data Analysis", "Udemy", "Beginner"),
        ("React Development", "Udemy", "Intermediate"),
        ("Docker Fundamentals", "Microsoft Learn", "Beginner"),
        ("Node.js Backend Development", "Udemy", "Intermediate"),
    ]

    for title, platform, level in courses:
        session.run(
            """
            MERGE (c:Course {title: $title})
            SET c.platform = $platform,
                c.level = $level
            """,
            title=title,
            platform=platform,
            level=level,
        )

def seed_projects(session):
    projects = [
        (
            "SkillGraph",
            "Career and skill relationship explorer"
        ),
        (
            "NetflixGPT",
            "AI-powered movie recommendation application"
        ),
        (
            "ECommerce API",
            "Backend API for an e-commerce application"
        ),
        (
            "Sentiment Analyzer",
            "Text sentiment analysis application"
        ),
        (
            "Portfolio Website",
            "Personal portfolio web application"
        ),
    ]

    for name, description in projects:
        session.run(
            """
            MERGE (p:Project {name: $name})
            SET p.description = $description
            """,
            name=name,
            description=description,
        )
    
def seed_person_skills(session):

    person_skills = {
        "Darshan": [
            "Python",
            "React",
            "SQL",
            "Machine Learning",
        ],
        "Ananya": [
            "JavaScript",
            "React",
            "Node.js",
            "SQL",
        ],
        "Rahul": [
            "Java",
            "Python",
            "SQL",
            "Docker",
        ],
    }

    for person, skills in person_skills.items():
        for skill in skills:
            session.run(
                """
                MATCH (p:Person {name: $person})
                MATCH (s:Skill {name: $skill})
                MERGE (p)-[:HAS_SKILL]->(s)
                """,
                person=person,
                skill=skill,
            )

def seed_job_skills(session):

    job_skills = {
        "AI Engineer": [
            "Python",
            "Machine Learning",
            "SQL",
            "Docker",
        ],
        "ML Engineer": [
            "Python",
            "Machine Learning",
            "SQL",
        ],
        "Backend Developer": [
            "Python",
            "Node.js",
            "SQL",
            "Docker",
        ],
        "Frontend Developer": [
            "JavaScript",
            "React",
        ],
        "Data Analyst": [
            "Python",
            "SQL",
        ],
    }

    for job, skills in job_skills.items():
        for skill in skills:
            session.run(
                """
                MATCH (j:Job {title: $job})
                MATCH (s:Skill {name: $skill})
                MERGE (j)-[:REQUIRES]->(s)
                """,
                job=job,
                skill=skill,
            )

def seed_company_jobs(session):

    company_jobs = {
        "Google": [
            "AI Engineer",
        ],
        "Microsoft": [
            "ML Engineer",
        ],
        "Amazon": [
            "Backend Developer",
        ],
        "Infosys": [
            "Frontend Developer",
            "Data Analyst",
        ],
    }

    for company, jobs in company_jobs.items():
        for job in jobs:
            session.run(
                """
                MATCH (c:Company {name: $company})
                MATCH (j:Job {title: $job})
                MERGE (c)-[:OFFERS]->(j)
                """,
                company=company,
                job=job,
            )

def seed_course_skills(session):

    course_skills = {
        "Python Fundamentals": ["Python"],
        "Machine Learning Basics": ["Machine Learning"],
        "SQL for Data Analysis": ["SQL"],
        "React Development": ["React"],
        "Docker Fundamentals": ["Docker"],
        "Node.js Backend Development": ["Node.js"],
    }

    for course, skills in course_skills.items():
        for skill in skills:
            session.run(
                """
                MATCH (c:Course {title: $course})
                MATCH (s:Skill {name: $skill})
                MERGE (c)-[:TEACHES]->(s)
                """,
                course=course,
                skill=skill,
            )

def seed_person_projects(session):

    person_projects = {
        "Darshan": [
            "SkillGraph",
            "NetflixGPT",
            "Sentiment Analyzer",
        ],
        "Ananya": [
            "Portfolio Website",
            "ECommerce API",
        ],
        "Rahul": [
            "ECommerce API",
        ],
    }

    for person, projects in person_projects.items():
        for project in projects:
            session.run(
                """
                MATCH (p:Person {name: $person})
                MATCH (pr:Project {name: $project})
                MERGE (p)-[:BUILT]->(pr)
                """,
                person=person,
                project=project,
            )
        
def seed_project_skills(session):

    project_skills = {
        "SkillGraph": [
            "Python",
            "React",
            "SQL",
        ],
        "NetflixGPT": [
            "React",
            "JavaScript",
            "Python",
        ],
        "ECommerce API": [
            "Node.js",
            "JavaScript",
            "SQL",
        ],
        "Sentiment Analyzer": [
            "Python",
            "Machine Learning",
        ],
        "Portfolio Website": [
            "React",
            "JavaScript",
        ],
    }

    for project, skills in project_skills.items():
        for skill in skills:
            session.run(
                """
                MATCH (p:Project {name: $project})
                MATCH (s:Skill {name: $skill})
                MERGE (p)-[:USES]->(s)
                """,
                project=project,
                skill=skill,
            )

def main():

    with driver.session() as session:

        seed_people(session)
        seed_skills(session)
        seed_jobs(session)
        seed_companies(session)
        seed_courses(session)
        seed_projects(session)

        seed_person_skills(session)
        seed_job_skills(session)
        seed_company_jobs(session)
        seed_course_skills(session)
        seed_person_projects(session)
        seed_project_skills(session)

    print("Seed completed successfully!")

if __name__ == "__main__":
    main()
    driver.close()
