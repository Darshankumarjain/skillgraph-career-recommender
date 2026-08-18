import { useState } from "react";

import {
  getJobMatches,
  getGraph,
} from "./api/jobs";

import JobCard from "./components/JobCard";

import SkillGraph from "./components/SkillGraph";


function App() {

  const [person, setPerson] =
    useState("Darshan");

  const [jobs, setJobs] =
    useState([]);

  const [loading, setLoading] =
    useState(false);

  const [graph, setGraph] =
    useState(null);

  const [searched, setSearched] =
    useState(false);


  const searchJobs = async () => {

    if (!person.trim()) {
      return;
    }


    try {

      setLoading(true);

      setSearched(true);


      const [
        jobData,
        graphData,
      ] = await Promise.all([

        getJobMatches(person),

        getGraph(person),

      ]);


      setJobs(
        jobData.results
      );

      setGraph(
        graphData
      );


    } catch (error) {

      console.error(
        "Failed to fetch data:",
        error
      );

    } finally {

      setLoading(false);

    }

  };


  return (

    <div className="app-container">

      {/* ---------------------------------- */}
      {/* HEADER */}
      {/* ---------------------------------- */}

      <header className="hero">

        <h1>
          SkillGraph
        </h1>

        <p>
          Find jobs that match your
          skills and discover what to
          learn next.
        </p>


        <div className="search-box">

          <input
            value={person}
            onChange={(event) =>
              setPerson(
                event.target.value
              )
            }
            placeholder="Enter person name"
          />

          <button
            onClick={searchJobs}
            disabled={loading}
          >
            {loading
              ? "Searching..."
              : "Find Jobs"}
          </button>

        </div>

      </header>


      {/* ---------------------------------- */}
      {/* LOADING */}
      {/* ---------------------------------- */}

      {loading && (

        <div className="loading">
          Finding the best matches...
        </div>

      )}


      {/* ---------------------------------- */}
      {/* JOB RESULTS */}
      {/* ---------------------------------- */}

      {!loading &&
        searched &&
        jobs.length > 0 && (

          <section>

            <h2>
              Matching Jobs
            </h2>

            <div className="jobs">

              {jobs.map(
                (job) => (

                  <JobCard
                    key={`${job.job}-${job.company}`}
                    job={job}
                    person={person}
                  />

                )
              )}

            </div>

          </section>

        )}


      {/* ---------------------------------- */}
      {/* NO RESULTS */}
      {/* ---------------------------------- */}

      {!loading &&
        searched &&
        jobs.length === 0 && (

          <div className="empty">

            <h3>
              No matching jobs found
            </h3>

            <p>
              Try another person name.
            </p>

          </div>

        )}


      {/* ---------------------------------- */}
      {/* GRAPH */}
      {/* ---------------------------------- */}

      {!loading &&
        graph && (

          <section>

            <h2>
              Skill Graph
            </h2>

            <SkillGraph
              graph={graph}
            />

          </section>

        )}

    </div>

  );
}


export default App;