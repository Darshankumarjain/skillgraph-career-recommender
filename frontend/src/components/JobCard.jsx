import { useState } from "react";
import {
  getSkillGap,
  getCoursesForSkill,
} from "../api/jobs";

function JobCard({ job, person }) {
  const [skillGap, setSkillGap] = useState(null);
  const [loading, setLoading] = useState(false);

  const [courses, setCourses] = useState({});
  const [courseLoading, setCourseLoading] = useState(null);

  const handleSkillGap = async () => {
    try {
      setLoading(true);

      const data = await getSkillGap(
        person,
        job.job
      );

      setSkillGap(data);
    } catch (error) {
      console.error(
        "Failed to fetch skill gap:",
        error
      );
    } finally {
      setLoading(false);
    }
  };

  const handleCourses = async (skill) => {
    try {
      setCourseLoading(skill);

      const data = await getCoursesForSkill(skill);

      setCourses((previous) => ({
        ...previous,
        [skill]: data.courses,
      }));
    } catch (error) {
      console.error(
        "Failed to fetch courses:",
        error
      );
    } finally {
      setCourseLoading(null);
    }
  };

  return (
    <div className="job-card">

      {/* Job Header */}
      <div className="job-header">
        <div>
          <h3>{job.job}</h3>
          <p>{job.company}</p>
        </div>

        <div className="match">
          {job.match_percentage}%
        </div>
      </div>

      {/* Matched Skills */}
      <div className="skills">
        <h4>Matched Skills</h4>

        <div className="skill-list">
          {job.matched_skills.map((skill) => (
            <span
              key={skill}
              className="skill"
            >
              ✓ {skill}
            </span>
          ))}
        </div>
      </div>

      {/* Skill Gap Button */}
      <button
        onClick={handleSkillGap}
        disabled={loading}
      >
        {loading
          ? "Loading..."
          : "View Skill Gap"}
      </button>

      {/* Skill Gap */}
      {skillGap && (
        <div className="skill-gap">

          <h4>Missing Skills</h4>

          {skillGap.missing_skills.length === 0 ? (
            <p>
              You have all the required
              skills! 🎉
            </p>
          ) : (
            skillGap.missing_skills.map(
              (skill) => (
                <div
                  key={skill}
                  className="missing-skill-row"
                >

                  <div>
                    <span className="missing-skill">
                      ✗ {skill}
                    </span>

                    <button
                      onClick={() =>
                        handleCourses(skill)
                      }
                      disabled={
                        courseLoading === skill
                      }
                    >
                      {courseLoading === skill
                        ? "Loading..."
                        : "Find Courses"}
                    </button>
                  </div>

                  {/* Recommended Courses */}
                  {courses[skill] && (
                    <div className="courses">

                      {courses[skill].length === 0 ? (
                        <p>
                          No courses found.
                        </p>
                      ) : (
                        courses[skill].map(
                          (course) => (
                            <div
                              key={course.course}
                              className="course-card"
                            >
                              <strong>
                                {course.course}
                              </strong>

                              <p>
                                {course.platform}
                                {" · "}
                                {course.level}
                              </p>
                            </div>
                          )
                        )
                      )}

                    </div>
                  )}

                </div>
              )
            )
          )}

        </div>
      )}

    </div>
  );
}

export default JobCard;