import { useCallback, useEffect, useMemo, useState } from "react";
import { useSearchParams } from "react-router-dom";
import {
  Activity,
  BrainCircuit,
  BookOpen,
  CheckCircle2,
  CircleAlert,
  CircleHelp,
  Clock3,
  RefreshCw,
  Target,
  TrendingUp,
  Trophy,
  XCircle,
} from "lucide-react";

import api from "../services/api";
import DashboardLayout from "../components/DashboardLayout";
import "./LearnerAnalytics.css";

function formatPercent(value) {
  if (value === null || value === undefined || !Number.isFinite(Number(value))) {
    return "—";
  }

  return `${Number(value).toFixed(1)}%`;
}

function getTopicName(topicId, topicProgress) {
  const topic = topicProgress?.[String(topicId)];

  if (topic && typeof topic === "object") {
    return topic.topic_name || topic.title || String(topicId);
  }

  return String(topicId);
}

function getTopicList(ids, topicProgress) {
  if (!Array.isArray(ids)) return [];

  return ids.map((id) => ({
    id: String(id),
    name: getTopicName(id, topicProgress),
    score: topicProgress?.[String(id)]?.score ?? null,
  }));
}

function StatCard({ icon: Icon, label, value, detail, className = "" }) {
  return (
    <article className={`analytics-stat-card ${className}`}>
      <div className="analytics-stat-icon">
        <Icon size={21} />
      </div>
      <div className="analytics-stat-content">
        <span>{label}</span>
        <strong>{value}</strong>
        {detail && <small>{detail}</small>}
      </div>
    </article>
  );
}

function PerformanceChart({ scores = [] }) {
  const validScores = scores
    .map((item) => Number(item))
    .filter((item) => Number.isFinite(item));

  if (!validScores.length) {
    return (
      <div className="analytics-empty-chart">
        <Activity size={30} />
        <strong>No quiz trend available</strong>
        <span>Complete quizzes to generate your performance graph.</span>
      </div>
    );
  }

  const width = 700;
  const height = 230;
  const paddingX = 28;
  const paddingY = 25;

  const min = 0;
  const max = 100;

  const points = validScores.map((score, index) => {
    const x =
      validScores.length === 1
        ? width / 2
        : paddingX +
          (index / (validScores.length - 1)) * (width - paddingX * 2);

    const y =
      height -
      paddingY -
      ((score - min) / (max - min)) * (height - paddingY * 2);

    return { x, y, score };
  });

  const linePoints = points.map((point) => `${point.x},${point.y}`).join(" ");
  const areaPoints = [
    `${points[0].x},${height - paddingY}`,
    ...points.map((point) => `${point.x},${point.y}`),
    `${points[points.length - 1].x},${height - paddingY}`,
  ].join(" ");

  return (
    <div className="analytics-chart-wrap">
      <div className="analytics-chart-scale">
        <span>100%</span>
        <span>75%</span>
        <span>50%</span>
        <span>25%</span>
        <span>0%</span>
      </div>

      <svg
        className="analytics-performance-svg"
        viewBox={`0 0 ${width} ${height}`}
        role="img"
        aria-label="Quiz score trend"
        preserveAspectRatio="none"
      >
        {[0, 25, 50, 75, 100].map((value) => {
          const y =
            height -
            paddingY -
            (value / 100) * (height - paddingY * 2);

          return (
            <line
              key={value}
              x1={paddingX}
              x2={width - paddingX}
              y1={y}
              y2={y}
              className="analytics-chart-gridline"
            />
          );
        })}

        {validScores.length > 1 && (
          <polygon points={areaPoints} className="analytics-chart-area" />
        )}

        {validScores.length > 1 && (
          <polyline
            points={linePoints}
            className="analytics-chart-line"
          />
        )}

        {points.map((point, index) => (
          <g key={index}>
            <circle
              cx={point.x}
              cy={point.y}
              r="5"
              className="analytics-chart-point"
            />
            <title>
              Quiz {index + 1}: {point.score}%
            </title>
          </g>
        ))}
      </svg>

      <div className="analytics-chart-labels">
        {validScores.map((_, index) => (
          <span key={index}>
            {validScores.length === 1
              ? "Quiz 1"
              : `Quiz ${index + 1}`}
          </span>
        ))}
      </div>
    </div>
  );
}

function MasteryBar({ topic }) {
  const score = topic.score;
  const assessed = score !== null && score !== undefined;

  return (
    <div className="analytics-mastery-row">
      <div className="analytics-mastery-info">
        <span title={topic.name}>{topic.name}</span>
        <strong>{assessed ? formatPercent(score) : "Not assessed"}</strong>
      </div>

      <div className="analytics-mastery-track">
        {assessed && (
          <div
            className={`analytics-mastery-fill ${
              score >= 80
                ? "mastery-strong"
                : score >= 60
                  ? "mastery-good"
                  : score >= 40
                    ? "mastery-developing"
                    : "mastery-weak"
            }`}
            style={{
              width: `${Math.min(100, Math.max(0, Number(score)))}%`,
            }}
          />
        )}
      </div>
    </div>
  );
}

function TopicGroup({ title, topics, className, emptyText }) {
  return (
    <section className={`analytics-topic-group ${className}`}>
      <div className="analytics-topic-group-heading">
        <h4>{title}</h4>
        <span>{topics.length}</span>
      </div>

      {topics.length ? (
        <div className="analytics-topic-list">
          {topics.map((topic) => (
            <div className="analytics-topic-item" key={topic.id}>
              <span>{topic.name}</span>
              {topic.score !== null && topic.score !== undefined && (
                <strong>{formatPercent(topic.score)}</strong>
              )}
            </div>
          ))}
        </div>
      ) : (
        <p className="analytics-group-empty">{emptyText}</p>
      )}
    </section>
  );
}

function LearnerAnalytics() {
  const [searchParams] = useSearchParams();
  const requestedCourseId = searchParams.get("courseId");
  const [courses, setCourses] = useState([]);
  const [selectedCourseId, setSelectedCourseId] = useState("");
  const [analysis, setAnalysis] = useState(null);
  const [progress, setProgress] = useState(null);
  const [topics, setTopics] = useState([]);

  const [loadingCourses, setLoadingCourses] = useState(true);
  const [loadingAnalytics, setLoadingAnalytics] = useState(false);
  const [error, setError] = useState("");
  const [analysisError, setAnalysisError] = useState("");
  const [progressError, setProgressError] = useState("");

  const fetchCourses = useCallback(async () => {
    setLoadingCourses(true);
    setError("");

    try {
      const [courseResponse, enrollmentResponse] = await Promise.all([
        api.get("/courses/"),
        api.get("/enrollments/me"),
      ]);

      const allCourses = courseResponse.data || [];
      const enrollments = enrollmentResponse.data || [];

      const enrolledIds = new Set(
        enrollments.map((item) => String(item.course_id))
      );

      const enrolledCourses = allCourses.filter((course) =>
        enrolledIds.has(String(course.id))
      );

      setCourses(enrolledCourses);

      setSelectedCourseId((previous) => {
        // Prefer the course passed from Diagnostic Assessment.
        if (
          requestedCourseId &&
          enrolledCourses.some(
            (course) => String(course.id) === requestedCourseId
          )
        ) {
          return requestedCourseId;
        }

        // Preserve an existing valid selection.
        if (
          previous &&
          enrolledCourses.some((course) => String(course.id) === previous)
        ) {
          return previous;
        }

        // Otherwise use the first enrolled course.
        return enrolledCourses.length
          ? String(enrolledCourses[0].id)
          : "";
      });
    } catch (err) {
      setError(
        err.response?.data?.detail ||
          "Unable to load your enrolled courses."
      );
    } finally {
      setLoadingCourses(false);
    }
  }, [requestedCourseId]);

  const fetchAnalytics = useCallback(async (courseId) => {
    if (!courseId) return;

    setLoadingAnalytics(true);
    setAnalysis(null);
    setProgress(null);
    setTopics([]);
    setAnalysisError("");
    setProgressError("");

    const results = await Promise.allSettled([
      api.get(`/ai-analysis/course/${courseId}`),
      api.get(`/ai-progress/course/${courseId}`),
      api.get(`/topics/course/${courseId}`),
    ]);

    if (results[0].status === "fulfilled") {
      setAnalysis(results[0].value.data);
    } else {
      setAnalysisError(
        results[0].reason?.response?.data?.detail ||
          "AI learner analysis could not be loaded."
      );
    }

    if (results[1].status === "fulfilled") {
      setProgress(results[1].value.data);
    } else {
      setProgressError(
        results[1].reason?.response?.data?.detail ||
          "Course progress could not be loaded."
      );
    }

    if (results[2].status === "fulfilled") {
      setTopics(results[2].value.data || []);
    }

    setLoadingAnalytics(false);
  }, []);

  useEffect(() => {
    fetchCourses();
  }, [fetchCourses]);

  useEffect(() => {
    if (selectedCourseId) {
      fetchAnalytics(selectedCourseId);
    }
  }, [selectedCourseId, fetchAnalytics]);

  const performance =
    analysis?.performance || progress?.quiz_progress || {};

  const courseProgress = progress?.course_progress || {};
  const topicProgress = progress?.topic_progress || {};

  
  const topicRows = useMemo(() => {
    const mastery = analysis?.mastery || {};

    return topics
      .map((topic, index) => {
        const id = String(topic.source_topic_id || topic.id);
        const progressItem = topicProgress[id] || {};
        const score = Object.prototype.hasOwnProperty.call(mastery, id)
          ? mastery[id]
          : progressItem.score ?? null;

        return {
          id,
          name: topic.title || topic.topic_name || progressItem.topic_name || id,
          score,
          status: progressItem.status,
          order: topic.sequence_number ?? progressItem.order ?? index + 1,
          masteryLevel: progressItem.mastery_level,
        };
      })
      .sort((a, b) => a.order - b.order);
  }, [topics, topicProgress, analysis]);


  const knowledgeGaps = analysis || progress?.knowledge_gaps || {};

  const weakTopics = getTopicList(
    knowledgeGaps.weak_topics,
    topicProgress
  );

  const developingTopics = getTopicList(
    knowledgeGaps.developing_topics,
    topicProgress
  );

  const goodTopics = getTopicList(
    knowledgeGaps.good_topics,
    topicProgress
  );

  const strongTopics = getTopicList(
    knowledgeGaps.strong_topics,
    topicProgress
  );

  const unassessedTopics = getTopicList(
    knowledgeGaps.not_assessed,
    topicProgress
  );

  const selectedCourse = courses.find(
    (course) => String(course.id) === selectedCourseId
  );

  const examProgress = progress?.exam_progress || {};
  const examStages = examProgress.stages || [];

  const hasQuizData = Number(performance.total_quizzes || 0) > 0;

  const scoreTrend = performance.score_trend || [];

  const improvement = performance.improvement;

  return (
    <DashboardLayout
      title="Learner Analytics"
      subtitle="Explore your learning performance, topic mastery and AI-generated insights."
    >
      <main className="learner-analytics-page">
        <section className="analytics-hero">
          <div className="analytics-hero-content">
            <span className="analytics-eyebrow">
              <BrainCircuit size={15} />
              PERSONALIZED LEARNING INTELLIGENCE
            </span>

            <h2>Your learning journey, understood.</h2>

            <p>
              Track your actual quiz performance, discover knowledge gaps
              and understand your progress through Learnova's analysis
              pipeline.
            </p>
          </div>

          <div className="analytics-hero-visual">
            <BrainCircuit size={62} strokeWidth={1.3} />
          </div>
        </section>

        <section className="analytics-course-toolbar">
          <div>
            <span className="analytics-section-label">COURSE ANALYSIS</span>
            <h3>Select your course</h3>
            <p>Analytics are generated from your own learning history.</p>
          </div>

          <div className="analytics-course-actions">
            <select
              value={selectedCourseId}
              onChange={(event) => setSelectedCourseId(event.target.value)}
              disabled={loadingCourses || !courses.length}
              aria-label="Select enrolled course"
            >
              {courses.length === 0 && (
                <option value="">No enrolled courses</option>
              )}

              {courses.map((course) => (
                <option key={course.id} value={String(course.id)}>
                  {course.title}
                </option>
              ))}
            </select>

            <button
              type="button"
              className="analytics-refresh-button"
              onClick={() => fetchAnalytics(selectedCourseId)}
              disabled={!selectedCourseId || loadingAnalytics}
              aria-label="Refresh analytics"
            >
              <RefreshCw
                size={17}
                className={loadingAnalytics ? "analytics-spinning" : ""}
              />
              Refresh
            </button>
          </div>
        </section>

        {loadingCourses && (
          <div className="analytics-state">
            <RefreshCw className="analytics-spinning" size={28} />
            <h3>Loading your courses</h3>
          </div>
        )}

        {error && (
          <div className="analytics-error" role="alert">
            <CircleAlert size={20} />
            <span>{error}</span>
            <button type="button" onClick={fetchCourses}>
              Try again
            </button>
          </div>
        )}

        {!loadingCourses && !error && courses.length === 0 && (
          <div className="analytics-state">
            <BookOpen size={34} />
            <h3>No enrolled courses yet</h3>
            <p>Enroll in a course to start viewing your learner analytics.</p>
          </div>
        )}

        {selectedCourse && (
          <div className="analytics-selected-course">
            <BookOpen size={17} />
            <span>
              Currently analysing: <strong>{selectedCourse.title}</strong>
            </span>
            {selectedCourse.course_code && (
              <span className="analytics-course-code">
                {selectedCourse.course_code}
              </span>
            )}
          </div>
        )}

        {loadingAnalytics && (
          <div className="analytics-state">
            <RefreshCw className="analytics-spinning" size={28} />
            <h3>Analysing your learning data</h3>
            <p>
              Fetching quiz history, calculating mastery and preparing
              your progress report.
            </p>
          </div>
        )}

        {!loadingAnalytics && selectedCourseId && (
          <>
            {(analysisError || progressError) && (
              <div className="analytics-error" role="alert">
                <CircleAlert size={20} />
                <div>
                  {analysisError && <p>Analysis: {analysisError}</p>}
                  {progressError && <p>Progress: {progressError}</p>}
                </div>
              </div>
            )}

            {!analysis && !progress ? (
              <div className="analytics-state">
                <CircleAlert size={30} />
                <h3>Analytics are currently unavailable</h3>
                <p>
                  Check the backend API response and try refreshing.
                </p>
              </div>
            ) : (
              <>
                <section className="analytics-section">
                  <div className="analytics-heading">
                    <div>
                      <span className="analytics-section-label">
                        PERFORMANCE OVERVIEW
                      </span>
                      <h3>Your learning performance</h3>
                      <p>
                        Metrics calculated from your submitted quiz attempts.
                      </p>
                    </div>
                  </div>

                  <div className="analytics-stats-grid">
                    <StatCard
                      icon={Target}
                      label="Average Score"
                      value={formatPercent(performance.average_score)}
                      detail="Mean quiz percentage"
                    />
                    <StatCard
                      icon={Activity}
                      label="Overall Accuracy"
                      value={formatPercent(performance.overall_accuracy)}
                      detail="Correct answers / total questions"
                    />
                    <StatCard
                      icon={BookOpen}
                      label="Quizzes Attempted"
                      value={performance.total_quizzes ?? 0}
                      detail="Submitted quiz attempts"
                    />
                    <StatCard
                      icon={CheckCircle2}
                      label="Correct Answers"
                      value={performance.total_correct ?? 0}
                      detail={`${performance.total_incorrect ?? 0} incorrect answers`}
                    />
                  </div>
                </section>

                <section className="analytics-main-grid">
                  <article className="analytics-panel analytics-chart-panel">
                    <div className="analytics-panel-heading">
                      <div>
                        <span className="analytics-section-label">
                          PERFORMANCE TREND
                        </span>
                        <h3>Quiz score progression</h3>
                      </div>

                      <TrendingUp size={21} />
                    </div>

                    {hasQuizData ? (
                      <>
                        <div className="analytics-chart-summary">
                          <strong>
                            {formatPercent(performance.average_score)}
                          </strong>
                          <span>Average quiz score</span>

                          {improvement !== null &&
                            improvement !== undefined && (
                              <span
                                className={`analytics-improvement ${
                                  improvement >= 0 ? "positive" : "negative"
                                }`}
                              >
                                {improvement >= 0 ? "+" : ""}
                                {Number(improvement).toFixed(1)} percentage
                                points from first to latest attempt
                              </span>
                            )}
                        </div>

                        <PerformanceChart scores={scoreTrend} />
                      </>
                    ) : (
                      <PerformanceChart />
                    )}
                  </article>

                  <article className="analytics-panel analytics-progress-panel">
                    <div className="analytics-panel-heading">
                      <div>
                        <span className="analytics-section-label">
                          COURSE COMPLETION
                        </span>
                        <h3>Topic progress</h3>
                      </div>
                      <Trophy size={21} />
                    </div>

                    <div className="analytics-progress-circle-wrap">
                      <div
                        className="analytics-progress-circle"
                        style={{
                          "--progress":
                            courseProgress.course_progress_pct || 0,
                        }}
                      >
                        <div>
                          <strong>
                            {courseProgress.course_progress_pct ?? 0}%
                          </strong>
                          <span>Completed</span>
                        </div>
                      </div>
                    </div>

                    <div className="analytics-progress-counts">
                      <div>
                        <strong>
                          {courseProgress.completed_topics ?? 0}
                        </strong>
                        <span>Completed</span>
                      </div>
                      <div>
                        <strong>
                          {courseProgress.assessed_topics ?? 0}
                        </strong>
                        <span>Assessed</span>
                      </div>
                      <div>
                        <strong>
                          {courseProgress.unassessed_topics ?? 0}
                        </strong>
                        <span>Not assessed</span>
                      </div>
                    </div>
                  </article>
                </section>

                <section className="analytics-section">
                  <div className="analytics-heading">
                    <div>
                      <span className="analytics-section-label">
                        TOPIC MASTERY
                      </span>
                      <h3>Understand your topic-wise performance</h3>
                      <p>
                        Mastery scores are calculated by the existing
                        learner-analysis pipeline.
                      </p>
                    </div>
                  </div>

                  {topicRows.length ? (
                    <div className="analytics-panel analytics-mastery-panel">
                      <div className="analytics-mastery-legend">
                        <span><i className="legend-strong" /> Strong</span>
                        <span><i className="legend-good" /> Good</span>
                        <span><i className="legend-developing" /> Developing</span>
                        <span><i className="legend-weak" /> Weak</span>
                        <span><i className="legend-unassessed" /> Not assessed</span>
                      </div>

                      <div className="analytics-mastery-list">
                        {topicRows.map((topic) => (
                          <MasteryBar key={topic.id} topic={topic} />
                        ))}
                      </div>
                    </div>
                  ) : (
                    <div className="analytics-state">
                      <CircleHelp size={28} />
                      <p>Topic mastery data is not available.</p>
                    </div>
                  )}
                </section>

                <section className="analytics-section">
                  <div className="analytics-heading">
                    <div>
                      <span className="analytics-section-label">
                        KNOWLEDGE GAP ANALYSIS
                      </span>
                      <h3>Discover your learning strengths and gaps</h3>
                      <p>
                        Topics are grouped using the backend's existing
                        mastery classification.
                      </p>
                    </div>
                  </div>

                  <div className="analytics-gap-grid">
                    <TopicGroup
                      title="Weak topics"
                      topics={weakTopics}
                      className="gap-weak"
                      emptyText="No weak topics identified."
                    />
                    <TopicGroup
                      title="Developing topics"
                      topics={developingTopics}
                      className="gap-developing"
                      emptyText="No developing topics identified."
                    />
                    <TopicGroup
                      title="Good topics"
                      topics={goodTopics}
                      className="gap-good"
                      emptyText="No good topics identified."
                    />
                    <TopicGroup
                      title="Strong topics"
                      topics={strongTopics}
                      className="gap-strong"
                      emptyText="No strong topics identified."
                    />
                    <TopicGroup
                      title="Not assessed"
                      topics={unassessedTopics}
                      className="gap-unassessed"
                      emptyText="All topics have been assessed."
                    />
                  </div>
                </section>

                <section className="analytics-section">
                  <div className="analytics-heading">
                    <div>
                      <span className="analytics-section-label">
                        EXAMINATION PROGRESS
                      </span>
                      <h3>Your examination stages</h3>
                      <p>
                        Status and latest scores from the progress-tracking
                        API.
                      </p>
                    </div>
                  </div>

                  <div className="analytics-exam-summary">
                    <div>
                      <strong>{examProgress.passed_stages ?? 0}</strong>
                      <span>Stages passed</span>
                    </div>
                    <div>
                      <strong>{examProgress.pending_stages ?? 0}</strong>
                      <span>Not passed</span>
                    </div>
                    <div>
                      <strong>{examProgress.total_stages ?? 0}</strong>
                      <span>Total stages</span>
                    </div>
                  </div>

                  <div className="analytics-exam-grid">
                    {examStages.map((stage) => (
                      <article
                        className={`analytics-exam-card exam-${stage.status}`}
                        key={stage.stage}
                      >
                        <div className="analytics-exam-icon">
                          {stage.status === "passed" ? (
                            <CheckCircle2 size={21} />
                          ) : stage.status === "failed" ? (
                            <XCircle size={21} />
                          ) : (
                            <Clock3 size={21} />
                          )}
                        </div>

                        <div>
                          <span>{stage.stage_name || stage.stage}</span>
                          <strong>
                            {stage.status === "passed"
                              ? "Passed"
                              : stage.status === "failed"
                                ? "Failed"
                                : "Pending"}
                          </strong>
                        </div>

                        <div className="analytics-exam-details">
                          <span>Attempts: {stage.attempts}</span>
                          <span>
                            Latest score: {formatPercent(stage.latest_score)}
                          </span>
                        </div>
                      </article>
                    ))}
                  </div>
                </section>

                <section className="analytics-pipeline">
                  <div className="analytics-heading">
                    <div>
                      <span className="analytics-section-label">
                        BEHIND THE ANALYSIS
                      </span>
                      <h3>How Learnova analyses your learning</h3>
                      <p>
                        Actual processing stages used by the integrated
                        learner-analysis pipeline.
                      </p>
                    </div>
                  </div>

                  <div className="analytics-pipeline-steps">
                    <div className="analytics-pipeline-step">
                      <BookOpen size={23} />
                      <strong>Quiz history</strong>
                      <span>Submitted learner attempts</span>
                    </div>

                    <div className="analytics-pipeline-arrow">→</div>

                    <div className="analytics-pipeline-step">
                      <Activity size={23} />
                      <strong>Performance</strong>
                      <span>Scores and accuracy</span>
                    </div>

                    <div className="analytics-pipeline-arrow">→</div>

                    <div className="analytics-pipeline-step">
                      <BrainCircuit size={23} />
                      <strong>Topic mastery</strong>
                      <span>Latest topic performance</span>
                    </div>

                    <div className="analytics-pipeline-arrow">→</div>

                    <div className="analytics-pipeline-step">
                      <Target size={23} />
                      <strong>Knowledge gaps</strong>
                      <span>Mastery-based classification</span>
                    </div>
                  </div>

                  <div className="analytics-pipeline-note">
                    <CircleAlert size={16} />
                    <span>
                      This pipeline reuses the existing analysis modules.
                      Its performance and mastery values are derived from
                      submitted quiz history, not fabricated predictions.
                    </span>
                  </div>
                </section>
              </>
            )}
          </>
        )}
      </main>
    </DashboardLayout>
  );
}

export default LearnerAnalytics;
