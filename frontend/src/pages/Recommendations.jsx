import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import DashboardLayout from "../components/DashboardLayout";
import api from "../services/api";
import "./Recommendations.css";

function Recommendations() {
  const navigate = useNavigate();
  const [recommendations, setRecommendations] = useState([]);
  const [courses, setCourses] = useState([]);
  const [selectedCourse, setSelectedCourse] = useState("all");
  const [selectedStatus, setSelectedStatus] = useState("all");
  const [loading, setLoading] = useState(true);
  const [generating, setGenerating] = useState(false);
  const [generatingAI, setGeneratingAI] = useState(false);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");

  const fetchRecommendations = async () => {
    try {
      const [recommendationsResponse, coursesResponse] =
        await Promise.all([
          api.get("/recommendations/me"),
          api.get("/courses/"),
        ]);

      setRecommendations(recommendationsResponse.data);
      setCourses(coursesResponse.data);
      setError("");
    } catch (err) {
      setError(
        err.response?.data?.detail ||
          "Failed to load recommendations."
      );
    } finally {
      setLoading(false);
    }
  };

  const generateRecommendations = async () => {
    try {
      setGenerating(true);
      setError("");
      setSuccess("");

      await api.post("/recommendations/generate");
      await fetchRecommendations();

      setSuccess("Recommendations generated successfully.");
    } catch (err) {
      setError(
        err.response?.data?.detail ||
          "Failed to generate recommendations."
      );
    } finally {
      setGenerating(false);
    }
  };

  // Hide outdated recommendations
  const activeRecommendations = recommendations.filter(
    (item) => String(item.status).toLowerCase() !== "superseded"
  );

  const courseFilteredRecommendations =
  selectedCourse === "all"
    ? activeRecommendations
    : activeRecommendations.filter(
        (item) => String(item.course_id) === selectedCourse
      );

  const filteredRecommendations =
    selectedStatus === "all"
      ? courseFilteredRecommendations
      : courseFilteredRecommendations.filter(
          (item) =>
            String(item.status).toLowerCase() === selectedStatus
      );

  const generateAIStudyPlan = async () => {
    try {
      setGeneratingAI(true);
      setError("");
      setSuccess("");

      const response = await api.post(
        "/recommendations/generate-study-plan"
      );

      await fetchRecommendations();

      setSuccess(
        `AI study plan generated successfully. ${
          response.data.generated_count
        } recommendations created or updated.`
      );
    } catch (err) {
      setError(
        err.response?.data?.detail ||
          "Failed to generate AI study plan."
      );
    } finally {
      setGeneratingAI(false);
    }
  };

  const updateStatus = async (id, status) => {
    try {
      setError("");
      setSuccess("");

      await api.patch(`/recommendations/${id}/status`, {
        status,
      });

      await fetchRecommendations();
      setSuccess("Recommendation status updated.");
    } catch (err) {
      setError(
        err.response?.data?.detail ||
          "Failed to update recommendation."
      );
    }
  };

  useEffect(() => {
    fetchRecommendations();
  }, []);

  return (
    <DashboardLayout
      title="Recommendations"
      subtitle="Personalized suggestions to improve your learning."
    >
      <div className="recommendations-page">

        <div className="recommendations-toolbar">
          <button
            className="recommendations-generate-button"
            onClick={generateRecommendations}
            disabled={generating || generatingAI}
          >
            {generating
              ? "Generating..."
              : "Generate Recommendations"}
          </button>

          <div className="recommendations-course-filter">
              <label htmlFor="recommendation-course">
                Filter by Course
              </label>

              <select
                id="recommendation-course"
                value={selectedCourse}
                onChange={(e) => setSelectedCourse(e.target.value)}
              >
                <option value="all">All Courses</option>

                {courses.map((course) => (
                  <option key={course.id} value={String(course.id)}>
                    {course.title}
                  </option>
                ))}
              </select>
            </div>

            <div className="recommendations-course-filter">
              <label htmlFor="recommendation-status">
                Filter by Status
              </label>

              <select
                id="recommendation-status"
                value={selectedStatus}
                onChange={(e) => setSelectedStatus(e.target.value)}
              >
                <option value="all">All Statuses</option>
                <option value="pending">Pending</option>
                <option value="accepted">Accepted</option>
                <option value="completed">Completed</option>
                <option value="dismissed">Dismissed</option>
              </select>
            </div>

          <button
            className="recommendations-ai-button"
            onClick={generateAIStudyPlan}
            disabled={generating || generatingAI}
          >
            {generatingAI
              ? "Generating AI Study Plan..."
              : "Generate AI Study Plan"}
          </button>
        </div>

        {error && (
          <p className="recommendations-error" role="alert">
            {error}
          </p>
        )}

        {success && (
          <p className="recommendations-success" role="status">
            {success}
          </p>
        )}

        {loading ? (
          <div className="recommendations-loading">
            Loading your recommendations...
          </div>
        ) : filteredRecommendations.length === 0 ? (
          <div className="recommendations-empty">
            <h3>
              {recommendations.length === 0
                ? "No Recommendations Yet"
                : "No Recommendations for This Course"}
            </h3>

            <p>
              {recommendations.length === 0
                ? "Your personalized learning suggestions will appear here. Generate recommendations or an AI study plan to get started."
                : "There are no recommendations for this course yet. Select another course or generate a new study plan."}
            </p>
          </div>
        ) : (
          <div className="recommendations-list">
            {filteredRecommendations.map((item) => {
              const course = courses.find(
                (course) => course.id === item.course_id
              );

              const status = String(
                item.status || "pending"
              ).toLowerCase();

              const isAIPlan =
                item.recommendation_type === "ai_study_plan";

              return (
                <article
                  key={item.id}
                  className={`recommendation-card ${
                    isAIPlan ? "ai-recommendation-card" : ""
                  }`}
                >
                  <h3>{item.title}</h3>

                  <p>
                    <strong>Course:</strong>{" "}
                    {course?.title || "Course unavailable"}
                  </p>

                  <p className="recommendation-description">
                    {item.description}
                  </p>

                  {item.reason && (
                    <p>
                      <strong>Why this is recommended:</strong>{" "}
                      {item.reason}
                    </p>
                  )}

                  <div className="recommendation-meta">
                    <span className="recommendation-type">
                      {isAIPlan ? "AI Study Plan" : item.recommendation_type}
                    </span>

                    <span className="recommendation-priority">
                      Priority {item.priority}
                    </span>

                    <span
                      className={`recommendation-status status-${status}`}
                    >
                      {item.status}
                    </span>
                  </div>

                  {status === "pending" && (
                    <div className="recommendation-actions">
                      <button
                        className="recommendation-accept-button"
                        onClick={() =>
                          updateStatus(item.id, "accepted")
                        }
                      >
                        Accept
                      </button>

                      <button
                        className="recommendation-dismiss-button"
                        onClick={() =>
                          updateStatus(item.id, "dismissed")
                        }
                      >
                        Dismiss
                      </button>
                    </div>
                  )}

                  {status === "accepted" && (
                  <div className="recommendation-actions">

                    {item.topic_id && (
                      <button
                        className="recommendation-accept-button"
                        onClick={() =>
                          navigate(`/topics/${item.topic_id}/materials`)
                        }
                      >
                        Start Learning
                      </button>
                    )}

                    <button
                      className="recommendation-complete-button"
                      onClick={() =>
                        updateStatus(item.id, "completed")
                      }
                    >
                      Mark as Completed
                    </button>

                  </div>
                  )}
                </article>
              );
            })}
          </div>
        )}
      </div>
    </DashboardLayout>
  );
}

export default Recommendations;
