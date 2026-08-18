


# SkillGraph

A graph-based career recommendation system built with **CognoDB, FastAPI, and React**.

SkillGraph matches a person's skills with job requirements, calculates match percentage, identifies missing skills, recommends courses, and visualizes the relationships in an interactive graph.

## Features

- 🔎 Job matching
- 📊 Skill match percentage
- 🧩 Skill gap analysis
- 📚 Course recommendations
- 🕸️ Interactive skill graph

## Tech Stack

- **Frontend:** React, Vite, Axios, React Flow
- **Backend:** Python, FastAPI
- **Database:** CognoDB
- **Query:** Cypher

## Graph Model

```text
Person ──HAS_SKILL──> Skill
Job ──REQUIRES──> Skill
Company ──OFFERS──> Job
Course ──TEACHES──> Skill
````

## Run Locally

### Backend

```bash
pip install -r requirements.txt
uvicorn backend.main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## Example

```text
Darshan
   ↓
Skills
   ↓
Matching Jobs
   ↓
Skill Gap
   ↓
Recommended Courses
```
