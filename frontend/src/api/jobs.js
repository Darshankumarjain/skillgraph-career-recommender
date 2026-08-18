import axios from "axios";

const API_URL =
  "https://skillgraph-career-recommender.onrender.com";


// --------------------------------------------------
// JOB MATCHING
// --------------------------------------------------

export async function getJobMatches(person) {

  const response = await axios.get(
    `${API_URL}/api/jobs/match`,
    {
      params: {
        person: person,
      },
    }
  );

  return response.data;
}


// --------------------------------------------------
// SKILL GAP
// --------------------------------------------------

export async function getSkillGap(
  person,
  job
) {

  const response = await axios.get(
    `${API_URL}/api/jobs/${encodeURIComponent(job)}/skill-gap`,
    {
      params: {
        person: person,
      },
    }
  );

  return response.data;
}


// --------------------------------------------------
// COURSES
// --------------------------------------------------

export async function getCoursesForSkill(
  skill
) {

  const response = await axios.get(
    `${API_URL}/api/skills/${encodeURIComponent(skill)}/courses`
  );

  return response.data;
}


// --------------------------------------------------
// GRAPH
// --------------------------------------------------

export async function getGraph(
  person
) {

  const response = await axios.get(
    `${API_URL}/api/graph`,
    {
      params: {
        person: person,
      },
    }
  );

  return response.data;
}