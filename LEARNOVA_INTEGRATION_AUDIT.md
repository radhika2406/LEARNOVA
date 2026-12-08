# Learnova Integration Audit

## 1. Audit Objective

Verify that the original AI and assessment modules are correctly
connected to the backend, database and frontend.

Preserve the original AI team's algorithms wherever possible.
Do not declare integration complete without runtime evidence.

## 2. Project Architecture

- Frontend: React, JSX, CSS, Axios
- Backend: FastAPI
- Database: PostgreSQL
- ORM: SQLAlchemy
- Database migrations: Alembic
- AI engine: Original Python AI modules
- Assessment engine: Original Python assessment modules

## 3. Audit Progress

| Phase | Description | Status |
|---|---|---|
| A1 | Module inventory | Completed |
| A2 | Original source review | Completed |
| A3 | Initial dependency mapping | Completed |
| A4 | Static backend connectivity | Completed |
| A5 | Dataset and database verification | Completed |
| A6 | Standalone runtime testing | Completed |
| A7 | Backend runtime integration | Pending |
| A8 | Persistence and feedback verification | Pending |
| A9 | Corrections and regression testing | Pending |
| A10 | Targeted Revision completion | Pending |
| A11 | Remaining AI integrations | Pending |
| A12 | Frontend integration | Pending |
| A13 | End-to-end verification | Pending |

## 4. Original Module Inventory

### ai_engine/common
- course_config.py
- schemas.py

### ai_engine/learner_analysis
- analysis_pipeline.py
- diagnostic_report.py
- diagnostic_workflow.py
- knowledge_gap.py
- mastery.py
- performance_analysis.py
- profile.py
- progress_tracking.py

### ai_engine/llm
- ai_explainer.py

### ai_engine/recommendation
- adapter.py
- adaptive_learning.py
- config.py
- plan_adapter.py
- reason_text.py
- study_planner.py
- topic_recommender.py

### assessment/question_management
- loader.py
- validator.py

### assessment/scoring
- evaluator.py
- exam_manager.py
- initial_assessment.py
- quiz_generator.py
- score_quiz.py
- targeted_revision.py

Total substantive original modules: 26
Successful module imports: 26
Failed module imports: 0

## 5. Dataset and Database Verification

- Categories: 3
- Courses: 12
- Topics: 192
- Quizzes: 192
- Questions: 1152
- Topics per course: 16
- Questions per course: 96
- Easy questions: 576
- Medium questions: 384
- Hard questions: 192
- Original dataset validator: 12/12 courses passed
- Source-to-database topic mismatches: 0
- Source-to-database question mismatches: 0
- Course metadata comparison issues: 0

Known dataset quality findings remain open.

### Database Course Mapping

| Course code | Database ID |
|---|---:|
| data_science | 2 |
| deep_learning | 3 |
| machine_learning | 4 |
| neural_networks | 5 |
| computer_networks | 6 |
| dbms | 7 |
| oop | 8 |
| operating_systems | 9 |
| cpp | 10 |
| dsa | 11 |
| java | 12 |
| python | 13 |

## 6. Static Backend Integration Mapping

### Direct original module connections

| Backend service | Original AI or assessment functions |
|---|---|
| ai_learner_analysis_service.py | analyze_learner, identify_knowledge_gaps |
| ai_progress_service.py | build_progress_report |
| ai_study_plan_service.py | from_backend_format, to_frontend_format, build_plan, adapt_plan |
| diagnostic_assessment_service.py | generate_initial_assessment, evaluate_initial_assessment |
| exam_service.py | generate_stage_exam, record_exam_attempt, STAGE_METADATA |
| targeted_revision_service.py | generate_targeted_revision |

### Original modules without direct backend integration paths

- diagnostic_report.py
- diagnostic_workflow.py
- profile.py
- ai_explainer.py
- validator.py
- quiz_generator.py
- score_quiz.py

Absence of a direct import does not automatically establish a defect.
Some modules may be offline utilities or have separate implementations.
Actual runtime execution and architectural requirements must be verified.

## 7. Standalone Runtime Test Results

| Step | Functionality | Passed | Failed |
|---|---|---:|---:|
| A6.3 | Quiz scoring | 768 | 0 |
| A6.4 | Quiz edge cases | 696 | 0 |
| A6.5 | Diagnostic assessment | 72 | 0 |
| A6.6 | Diagnostic workflow | 48 | 0 |
| A6.7 | Stage examinations | 312 | 0 |
| A6.8 | Examination edge cases | 252 | 0 |
| A6.9 | Learner profile | 317 | 0 |
| A6.10 | Mastery and knowledge gaps | 261 | 0 |
| A6.11 | Learner analysis pipeline | 240 | 0 |
| A6.12 | Progress tracking | 264 | 0 |
| A6.13 | Targeted Revision | 1716 | 0 |
| A6.14 | Recommendation adapter | 346 | 0 |
| A6.15 | Topic recommendation | 212 | 0 |
| A6.16 | Study planner and reason generator | 1169 | 0 |
| A6.17 | Plan adapter | 264 | 0 |
| A6.18 | Adaptive learning | 2244 | 0 |
| A6.19 | AI explainer with mocked provider | 3480 | 0 |
| TOTAL | Planned functional tests | 12661 | 0 |

These results establish tested standalone behavior only.
They do not certify complete backend integration.

## 8. Audit Findings Register

All findings remain open for investigation, correction or design approval.
The register includes defects, risks, integration gaps and limitations.

| ID | Finding |
|---|---|
| AUD-001 | Original latest or weighted mastery differs from backend running-average and diagnostic mastery |
| AUD-002 | Partial-answer scoring can inflate quiz and exam scores |
| AUD-003 | Legacy Python-specific fallback configuration |
| AUD-004 | Relative dataset paths depend on working directory |
| AUD-005 | Unsafe learner ID conversion and fallback to user ID 1 |
| AUD-006 | Python-specific AI explainer prompt and silent provider fallback |
| AUD-007 | Profile validator and recommendation adapter validation differ |
| AUD-008 | Performance analysis requires chronological data and exact rounded percentages |
| AUD-009 | Progress completion threshold consistency requires verification |
| AUD-010 | Original mastery output overridden by database mastery in learner analysis |
| AUD-011 | Potential mastery inconsistency between progress and learner analysis |
| AUD-012 | Original diagnostic workflow and report bypassed |
| AUD-013 | Separate backend normal quiz scoring implementation |
| AUD-014 | Original quiz generator not directly integrated |
| AUD-015 | Original profile validator not directly integrated |
| AUD-016 | Original AI explainer not directly integrated; separate AI Tutor provider |
| AUD-017 | Original dataset validator not connected to backend runtime |
| AUD-018 | Normal quiz persistence and mastery updates use separate commits |
| AUD-019 | Targeted Revision submission and feedback workflow incomplete |
| AUD-020 | Separate rule-based backend recommendation implementation |
| AUD-021 | Invalid Data Science prerequisite reference |
| AUD-022 | OOP syllabus category identifier inconsistency |
| AUD-023 | OOP topic prerequisite fields missing |
| AUD-024 | Dataset validator prerequisite and duplicate-ID coverage gaps |
| AUD-025 | Four prerequisite differences between CSV and JSON metadata |
| AUD-026 | Personalization metadata populated for only 6 of 192 topics |
| AUD-027 | Estimated study duration is 20 minutes for 186 of 192 topics |
| AUD-028 | Course importer skips existing courses instead of synchronizing changes |
| AUD-029 | Separate dataset validation implementations |
| AUD-030 | Course importer lacks prerequisite validation |
| AUD-031 | Learning material importer limited to Python |
| AUD-032 | Maintenance scripts depend on working directory |
| AUD-033 | Dependency declaration completeness requires verification |
| AUD-034 | Course dependency inspection uses hardcoded course ID |
| AUD-035 | Study planner can allocate less than its documented 10-minute minimum |
| AUD-036 | Plan adapter silently accepts or converts invalid study durations |
| AUD-037 | Adaptive engine accepts comparisons between different learners |
| AUD-038 | Adaptive engine accepts comparisons between different courses |
| AUD-039 | Allocation-only changes omitted from adaptive change summary |

Total findings: 39

## 9. Confirmed Runtime Issue Probes

| ID | Evidence | Cases |
|---|---|---:|
| AUD-002 | One correct submitted answer produces 100 percent score | 48 |
| AUD-005 | Invalid learner identities accepted or converted | 6 |
| AUD-006 | Non-Python courses receive Python tutor prompt | 11 |
| AUD-007 | Invalid profile durations accepted by recommendation adapter | 4 |
| AUD-035 | Five-minute allocation violates documented minimum | 1 |
| AUD-036 | Boolean, decimal, negative and excessive study durations accepted | 4 |
| AUD-037 | Cross-learner adaptation accepted | 1 |
| AUD-038 | Cross-course adaptation accepted | 1 |
| AUD-039 | Allocation changed from 10 to 12 minutes without change report | 1 |
| TOTAL | Separate problematic probes | 77 |

These probes are separate from the 12661 planned functional tests.
Production impact has not been established for every finding.

## 10. Targeted Revision Checkpoint

Targeted Revision implementation was paused at Step 48.

Completed before integration audit:
- Original revision generation engine
- Backend generation service
- GET revision endpoint
- Attempt and answer database models
- Alembic migration f5bbf00917ba
- Revision start service and endpoint
- Successful start endpoint test
- Python revision test: 9 topics and 27 questions

Pending:
- Revision submission endpoint
- Answer validation and scoring
- Atomic attempt and mastery persistence
- Revision history
- Learner analysis feedback
- Frontend integration
- End-to-end testing

## 11. Existing Audit Source Files

Previously collected and shared:

- LEARNOVA_AI_SOURCE_AUDIT.txt
- LEARNOVA_BACKEND_SOURCE_AUDIT.txt
- LEARNOVA_COURSE_DATASET_AUDIT.zip
- LEARNOVA_DATABASE_SOURCE_AUDIT.txt
- assessment/content/topics.csv

Reuse existing source evidence when available.
Request updated source only when necessary or when files have changed.
Never include credentials, API keys or sensitive learner data.

## 12. Remaining Verification Requirements

- Verify actual original module execution through backend services.
- Compare standalone outputs against backend outputs.
- Verify database identity and course isolation.
- Verify complete answer validation.
- Verify mastery consistency across all learning workflows.
- Verify transaction atomicity and persistence.
- Verify diagnostic report and recommendation integration.
- Verify live LLM connectivity separately from mocked tests.
- Verify generated explanation accuracy.
- Resolve all required findings.
- Complete frontend integration and end-to-end regression.

## 13. Current Checkpoint

Last completed runtime step: A6.19
Persistent audit checkpoint: A6.21
Next phase: A7 - Backend runtime integration

Planned standalone tests passed: 12661
Planned standalone tests failed: 0
Separate problematic probes: 77
Audit findings recorded: 39

Original application source files modified during audit: 0
Database records modified during audit: 0

Targeted Revision Step 48: PAUSED
Live LLM connectivity: NOT VERIFIED
Complete backend integration: NOT VERIFIED
Complete frontend integration: NOT VERIFIED

## 14. Working Rules

- Proceed one step at a time.
- Verify terminal output before marking a step complete.
- Reuse previously collected source files.
- Preserve original algorithms unless corrections are justified.
- Do not silently change mastery or assessment policies.
- Obtain team confirmation for unresolved architectural decisions.
- Record every correction and its regression test evidence.
- Update this audit file at meaningful checkpoints.
- Never claim complete integration based only on imports or HTTP 200.

---

## Checkpoint A7.9 - Backend Integration Audit

Checkpoint date: 2026-12-03

### 1. Overall audit status

- A1: Project inventory completed.
- A2: Original AI/ML source analysis completed.
- A3: Original module dependency analysis completed.
- A4: Initial backend integration mapping completed.
- A5: Curriculum dataset and database synchronization verified.
- A6: Standalone AI/ML runtime audit completed.
- A7.1 through A7.9: Backend integration audit completed for tested scopes.
- A7.10 through A7.15: Pending.
- A8 through A13: Pending.

Audit completion does not mean all identified issues have been corrected.

### 2. Cumulative assertion results

| Metric | Count |
|---|---:|
| Assertions executed | 400284 |
| Assertions passed | 400267 |
| Assertions failed | 17 |
| Recorded audit findings | 51 |

Failed assertions consist of:

- 11 historical topic mastery inconsistencies.
- 6 historical examination inconsistencies.

These counts include repeated scenarios and individual field comparisons.
They do not represent 400284 independent application features.
Separate policy and structural probes are not included in formal assertion totals.

### 3. Backend environment and application verification

A7.1:

- Python 3.14.10.
- Backend virtual environment verified.
- pip check passed.
- External dependency imports verified.
- Password hashing uses Argon2id.
- pwdlib and Pydantic are installed but not directly declared in requirements.
- Fresh-environment installation remains unverified.

A7.2:

- FastAPI application imports successfully.
- OpenAPI contains 52 paths and 60 operations.
- 20 router tag groups.
- No duplicate operation IDs.
- 24 of 24 initial HTTP and authentication checks passed.

### 4. Learner profile audit - A7.3

- 1150 assertions passed.
- Existing learner profiles inspected.
- Original AI profile validation is not directly connected.
- Backend profile validation differs from original AI validation.
- Actual study-plan service normalizes learner level to lowercase.
- Authenticated profile retrieval verified.
- Explicit null PATCH values may reach NOT NULL database fields.
- Actual profile write persistence testing deferred to A8.

### 5. Diagnostic assessment audit - A7.4

- 1828 assertions passed.
- All 12 courses verified.
- Diagnostic generation invokes original assessment generator.
- Diagnostic submission invokes original assessment evaluator.
- Full 24-question denominator preserved for partial and empty submissions.
- Diagnostic topic mastery calculations verified.
- Diagnostic workflow and diagnostic report modules are not directly integrated.
- Actual persistence testing deferred to A8.

### 6. Normal quiz audit - A7.5

- 49027 assertions passed.
- All 192 topics, 192 quizzes and 1152 questions verified.
- Public quiz question responses do not expose answer keys.
- Full assigned question set required for normal quiz submission.
- Original quiz_generator and score_quiz modules are not directly connected.
- Backend and original scoring compatibility verified.
- Integer versus two-decimal rounding differences recorded.
- Quiz attempt persistence occurs before separate mastery transaction.
- Atomicity and real database write testing remain pending.

### 7. Topic mastery audit - A7.6

| Substep | Passed | Failed |
|---|---:|---:|
| A7.6.1 Mastery service calculations | 286 | 0 |
| A7.6.2 Mastery policy comparison | 27648 | 0 |
| A7.6.3 Historical database consistency | 732 | 11 |
| A7.6.4 Authenticated mastery HTTP audit | 1094 | 0 |
| Total | 29760 | 11 |

Actual database evidence:

- 43 stored mastery records.
- 38 consistent records.
- 5 inconsistent records.
- No existing duplicate mastery records.
- No composite uniqueness protection for user_id and topic_id.
- 332 authenticated mastery HTTP requests.
- Zero observed cross-learner isolation failures.

Historical mastery discrepancies for learner 11:

| Course | Topic | Stored mastery | Reconstructed mastery |
|---|---|---:|---:|
| deep_learning | dl_intro_history | 33.34 | 33.34 |
| java | basics_syntax | 100 | 83.34 |
| java | data_types | 66.67 | 83.34 |
| python | variables | 66.67 | 58.34 |
| python | loops | 50 | 41.66 |

The deep_learning discrepancy concerns quiz_score_sum rather than final mastery.

Historical reconstruction uses the current backend mastery policy.
The precise historical cause has not been established.
Do not alter historical mastery until the intended mastery policy is agreed.

### 8. AI learner analysis audit - A7.7

| Substep | Passed | Failed |
|---|---:|---:|
| A7.7.1 Data adapters | 4531 | 0 |
| A7.7.2 Original AI pipeline | 2791 | 0 |
| A7.7.3 Authenticated HTTP verification | 3479 | 0 |
| Total | 10801 | 0 |

Verified:

- 8 learners and 12 courses.
- 96 learner-course combinations.
- 1536 learner-topic mastery values.
- 18 normal quiz attempts mapped.
- Original analysis pipeline invoked.
- Original performance analysis invoked.
- Original mastery module invoked.
- Original knowledge gap classification invoked.
- 480 monitored module and classifier calls in A7.7.2.
- 114 HTTP requests with zero ownership mismatches.

Policy findings:

- Original mastery output is replaced by stored combined mastery.
- 38 individual topic mastery differences.
- 6 learner-course scopes with mastery differences.
- 2 scopes with different knowledge gap classifications.
- 27 assessed topics without normal quiz history.
- Quiz performance output is preserved correctly.

### 9. AI progress tracking audit - A7.8

| Substep | Passed | Failed |
|---|---:|---:|
| A7.8.1 Original progress integration | 9990 | 0 |
| A7.8.2 Examination progress verification | 2507 | 0 |
| A7.8.3 Authenticated HTTP verification | 11544 | 0 |
| Total | 24041 | 0 |

Verified:

- Original progress tracking module is invoked.
- 96 learner-course combinations.
- 1536 topic progress values.
- 288 examination stages.
- Examination history adapter is connected.
- 114 progress HTTP requests.
- Zero ownership mismatches.

Cross-service inconsistencies:

- 38 mastery score differences.
- 30 mastery classification differences.
- 27 stored assessed topics appear unassessed in progress.
- 2 scopes with different course completion percentages.
- 2 scopes with different completed-topic sets used for examination eligibility.

Learner 11:

| Course | Progress module completion | Combined mastery completion |
|---|---:|---:|
| Java | 0% | 93.75% |
| Python | 0% | 37.5% |

Combined mastery figures reflect existing stored values and are not necessarily the final corrected values.

### 10. Stage examination audit - A7.9

| Substep | Passed | Failed |
|---|---:|---:|
| A7.9.1 Examination eligibility | 20352 | 0 |
| A7.9.2 Generation and start service | 19434 | 0 |
| A7.9.3 Submission and scoring | 229465 | 0 |
| A7.9.4 Historical examination consistency | 55 | 6 |
| A7.9.5 HTTP verification | 1669 | 0 |
| Total | 270975 | 6 |

Examination eligibility:

- 96 live learner-course scopes.
- 288 stage comparisons.
- 3060 synthetic boundary scenarios.
- One actual unlocking decision discrepancy.
- Java learner 11: combined mastery recognizes 15 completed topics while progress recognizes zero.
- Stage 1 unlocks under combined mastery and remains locked under progress-derived mastery.
- Standalone foreign prerequisite history accepted in 12 synthetic probes.
- Backend currently scopes examination history by learner and course.

Examination generation:

- 108 successful mocked start scenarios.
- 60 locked examination scenarios.
- 168 monitored original generator calls.
- 2736 generated questions verified.
- 108 unique generated examination IDs.
- Answer-key removal verified.
- Missing and duplicate question ID validation verified.
- Mocked rollback verified.

Examination topic coverage:

- 24 non-prefix completion scenarios.
- All 24 generated examinations contained uncompleted topics.
- 84 uncompleted topic occurrences.
- 240 questions from uncompleted topics.
- Stage 1 contained 18 of 30 questions from uncompleted topics per tested non-prefix scenario.
- Stage 2 contained 2 of 30 questions from uncompleted topics per tested non-prefix scenario.

Examination submission:

- 1236 mocked submission scenarios.
- 948 full-answer scenarios.
- 288 partial and skipped-answer scenarios.
- 1236 original scoring calls.
- 1236 original evaluator calls.
- 32880 question feedback details verified.
- Zero incorrect denominator occurrences.
- 396 passing examination outcomes.
- 840 failing examination outcomes.
- 9 invalid submission scenarios rejected.
- Sequential duplicate submission rejection verified.
- Mocked rollback verified.

Original standalone scoring weakness:

- 30 assigned questions.
- 3 correct submitted answers.
- Standalone denominator: 3.
- Standalone score: 100%, passed.
- Current backend denominator: 30.
- Current backend score: 10%, failed.
- Current backend mitigates this weakness for tested valid question snapshots.

Historical examination evidence:

- Both stored records belong to learner 11, Java, Stage 1.
- Both contain 30 assigned questions.
- Both contain 3 correct answers and 27 skipped questions.
- Record 1 stored score: 100%, passed.
- Record 1 reconstructed score: 10%, failed.
- Record 1 contains six historical inconsistencies.
- Record 2 stored score: 10%, failed.
- Record 2 reconstruction matches.
- Current AI examination history excludes record 1.
- No composite attempt numbering uniqueness constraint or index.
- No existing duplicate attempt number groups.

Examination HTTP verification:

- 461 HTTP requests.
- 104 examination history requests.
- 14 unauthorized foreign submission tests.
- Zero foreign submission failures.
- 2 repeated submission tests rejected.
- 287 locked examination starts rejected.
- 1 eligible examination start intentionally skipped to avoid database writes.
- Historical incorrect 100% result is still returned by GET /exams/me.
- Actual successful start and submission persistence tests remain pending.

### 11. Additional audit findings AUD-040 through AUD-051

| ID | Finding | Status |
|---|---|---|
| AUD-040 | Explicit null learner profile PATCH values can reach NOT NULL columns | Open |
| AUD-041 | Boolean course ID accepted by profile schema | Open |
| AUD-042 | Quiz flush failure outside service rollback scope and mastery commit failure without explicit rollback | Open |
| AUD-043 | Direct quiz service accepts invalid answer choice when request schema is bypassed | Open |
| AUD-044 | Mastery service accepts boolean and numeric string percentages | Open |
| AUD-045 | Five historical mastery records contain eleven inconsistent field comparisons | Open |
| AUD-046 | Missing composite uniqueness protection on topic mastery learner-topic pair | Open |
| AUD-047 | Progress completion and examination eligibility use different mastery sources; actual Stage 1 discrepancy confirmed | Open |
| AUD-048 | Standalone examination eligibility does not validate prerequisite history ownership | Open |
| AUD-049 | Examination unlock count and syllabus-prefix question selection policies are inconsistent | Open |
| AUD-050 | Missing composite uniqueness protection on examination attempt numbering | Open |
| AUD-051 | Examination history API returns historical incorrect passing result excluded by AI progress tracking | Open |

Existing finding updates:

- AUD-001: Original mastery and backend combined mastery policies differ.
- AUD-002: Historical examination denominator defect confirmed; current backend mitigations verified for tested paths.
- AUD-008: Existing normal quiz history adapter contract verified.
- AUD-010: Original mastery output replacement confirmed at runtime.
- AUD-011: Actual progress versus learner analysis inconsistencies measured.
- AUD-012: Original diagnostic workflow/report bypass confirmed.
- AUD-013: Original score_quiz not connected; scoring compatibility verified.
- AUD-014: Original quiz_generator not connected; question compatibility verified.
- AUD-015: Existing study-plan level normalization confirmed; profile validation discrepancies remain.
- AUD-018: Separate quiz and mastery transaction boundaries confirmed.
- AUD-033: Missing direct dependency declarations identified.

### 12. Remaining backend integration audit

- A7.10: Recommendation service integration.
- A7.11: Personalized AI study-plan integration.
- A7.12: Adaptive learning integration.
- A7.13: Targeted revision integration.
- A7.14: Original AI explainer and AI tutor integration.
- A7.15: Final original module integration coverage reconciliation.

### 13. Remaining implementation phases

- A8: Controlled persistence and feedback verification.
- A9: Resolve missing integrations, policy inconsistencies and confirmed defects.
- A10: Complete targeted revision submission workflow.
- A11: Complete remaining required AI/ML integrations.
- A12: Frontend integration.
- A13: End-to-end and regression verification.

### 14. Current continuation checkpoint

NEXT STEP: A7.10.1 - Recommendation service source and runtime integration audit.

Targeted revision implementation remains paused after successful start endpoint verification.

No application source or database changes were made during the A7.1 through A7.9 audit steps.

Historical examination and mastery records must be preserved until reconciliation is explicitly planned.

Audit scripts executed during this phase are ad hoc verification scripts, not yet a persistent automated regression test suite.

Do not claim complete project integration until required modules, persistence, frontend behavior and end-to-end flows are verified.


---

<!-- LEARNOVA_A7_FINAL_CHECKPOINT_V1 -->

# Final Phase A7 Backend Integration Audit Checkpoint

Checkpoint date: 2026-12-03

## Audit completion status

- A1: Project inventory completed.
- A2: Original AI/ML module understanding completed.
- A3: Module dependency analysis completed.
- A4: Backend integration mapping completed.
- A5: Dataset and database synchronization audit completed.
- A6: Standalone AI/ML runtime audit completed.
- A7.1 through A7.15.1: Backend integration audit completed
  within the documented test scopes.
- A8 through A13: Pending.

Audit completion does not mean that all application defects
have been corrected or all original modules are integrated.

## Final cumulative assertion results

- Total executed: 416878
- Passed: 416856
- Failed: 22
- Historical data assertion failures: 17
- Corrected audit harness failures: 5
- Recorded audit findings: 63

Separate problematic probes are recorded independently.
The interrupted recommendation HTTP audit is excluded from
the cumulative totals to prevent double counting.

## A7.10 Recommendation Integration Audit

### A7.10.1 Recommendation inventory

- 499 assertions: 494 passed, 5 failed.
- All 50 stored recommendations inspected.
- All eight learners inspected.
- Five failures were caused by the audit incorrectly treating
  the internal superseded status as invalid.
- Superseded is intentionally assigned by the AI study plan
  synchronization service.
- Five superseded records were confirmed.
- Duplicate accepted AI recommendations identified.
- Existing recommendation ownership and topic-course mappings
  were valid.

### A7.10.2 Rule-based recommendation generation

- 690 assertions passed.
- Verified quiz performance and learning progress rules.
- Verified recommendation priorities and synchronization.
- Stale pending quiz recommendations reproduced synthetically.
- Automatic completion of recommendations without materials
  reproduced synthetically.

### A7.10.3 Examination recommendation context

- 1404 assertions passed.
- 96 live learner-course scopes inspected.
- One scope contained usable examination performance:
  learner 11, Java, course 12.
- Valid examination attempt 2 contained 30 assigned questions.
- Ten topic-level examination performance records extracted.
- Historical invalid examination attempt 1 excluded.
- Six malformed examination payload probes identified
  incomplete defensive integrity validation.

### A7.10.4 Live recommendation consistency

- 568 assertions passed.
- 50 existing recommendations inspected.
- Eight read-only rule generation simulations.
- 138 recommendations generated in simulation.
- 113 generated outside current learner enrollments.
- 41 generated outside selected courses.
- 81 generated for five learners with no enrollments.
- Existing accepted duplicates: records 41 and 47,
  learner 11, Java course 12, topic 170.
- Database unchanged.

### A7.10.5B Recommendation HTTP integration

- Corrected HTTP audit completed.
- 2618 assertions passed.
- 1146 HTTP requests.
- 50 owned recommendation retrievals.
- 350 foreign recommendation retrievals rejected.
- 350 foreign recommendation updates rejected.
- 56 status validation scenarios.
- 200 mocked status updates.
- Eight mocked recommendation creations.
- 56 invalid creation scenarios.
- Eight rule generation scenarios.
- Eight AI generation scenarios.
- 16 AI error scenarios.
- 12 authentication scenarios.
- Five superseded recommendations returned.
- Five superseded-to-pending transitions accepted in probes.
- Database unchanged: True.

A7.10 total: 5779 assertions, 5774 passed, 5 corrected
audit-script failures.

## A7.11 Personalized AI Study Plan Integration

### A7.11.1 Live study plan integration

- 143 assertions passed.
- Eight learners, three existing learner profiles.
- Five missing profile rejections.
- Two original initial planner executions.
- One original adaptive planner execution.
- Fourteen recommendation cards verified.
- Learner 9: Java, 90 minutes, six topics.
- Learner 10: Machine Learning, 60 minutes, four topics.
- Learner 11: Python, 90 minutes, four topics.
- Original input and output adapters invoked.
- Correct learner-course topic mappings verified.
- Combined mastery inputs verified.
- Snapshot preparation verified.
- Database unchanged.

### A7.11.2 Twelve-course study planning

- 1944 assertions passed.
- All 12 courses covered.
- 192 database topics and 192 metadata topics.
- 50 study plan scenarios.
- 153 recommendation cards verified.
- Verified mastery activities, time budgets, prerequisite
  ordering against CSV metadata and topic mapping.
- Actual Java examination context combined with synthetic
  mastery scores to isolate examination influence.
- Without exam signal: advanced topic recommendations.
- With exam signal: data types, operators, conditionals,
  loops and methods recommended for relearning.
- Actual original planner executed.
- No database writes.

### A7.11.3 Validation and synchronization

- 44 assertions passed.
- Six invalid configuration scenarios rejected.
- Matching pending recommendation reused.
- Existing record identity preserved.
- Outdated pending recommendation marked superseded.
- Three new recommendations prepared.
- One analysis snapshot prepared.
- Simulated commit failure propagated.
- Rollback invocation verified.
- No database writes.

A7.11 total: 2131 passed, zero failed.

## A7.12 Adaptive Learning Integration

### A7.12.1 Adaptive runtime integration

- 1563 assertions passed.
- Twelve courses, 74 scenarios.
- 293 recommendation cards verified.
- First assessment, improvement, deterioration, unchanged
  mastery and prerequisite achievement tested.
- Original adaptive algorithm invoked by backend.
- Python example: variables mastery improved from 25 to 90.
- Updated plan removed variables and added lists.
- Allocation-only change from 10 to 12 minutes correctly
  changed the plan but produced no adaptive change messages.
- Existing AUD-039 reconfirmed.
- No database writes.

### A7.12.2 Snapshot integrity and isolation

- 311 assertions passed.
- Two existing snapshots inspected.
- Both belong to learner 11, Python course 13.
- Both stored payloads passed integrity checks.
- Snapshot 2 correctly selected as latest.
- 96 learner-course SQL scopes verified.
- One populated scope and 95 empty scopes.
- Composite user-course-created_at index confirmed.
- Three separate malformed snapshot probes accepted:
  foreign learner identity, foreign course and unknown topic.
- No actual unauthorized cross-learner access demonstrated.
- New cards retained current learner ownership.
- No database writes.

A7.12 total: 1874 passed, zero failed.

## A7.13 Targeted Revision Integration

### A7.13.1 Revision generation

- 5929 assertions passed.
- Twelve courses covered.
- Ten live learner-course scopes.
- Four live scopes requiring revision.
- 48 synthetic scenarios.
- 900 questions verified.
- Original generator invocation confirmed.
- Question ownership and content verified.
- Correct answers and explanations removed from responses.
- Invalid question counts rejected.
- Revision uses combined diagnostic and quiz mastery;
  unlike study planning, it does not incorporate exam scores.
- Policy consistency requires review.
- No database writes.

### A7.13.2 Revision attempt integrity

- 355 assertions passed.
- One stored attempt, zero stored answers.
- Attempt 1: learner 11, Python, 27 questions.
- Status in_progress, score zero.
- All 27 stored question mappings valid.
- Twelve mocked successful attempt creation scenarios.
- Twelve no-revision scenarios.
- 72 generated question mappings verified.
- Missing mapping rejected.
- Commit failure propagation and rollback verified.
- Identifier-only attempt snapshot confirmed.
- Missing unique attempt-question constraint confirmed.
- Malformed duplicate assigned question probe accepted.
- No actual duplicate stored answers.
- No database writes.

### A7.13.3 Revision HTTP integration

- 193 assertions passed.
- 24 HTTP requests.
- Authentication, input validation and error mapping passed.
- Actual no-revision start passed.
- Successful revision start response mocked.
- GET /targeted-revision/course/{course_id} registered.
- POST /targeted-revision/course/{course_id}/start registered.
- No revision submission route exists.
- Database unchanged.

A7.13 total: 6477 passed, zero failed.

Revision submission, scoring, answer feedback, atomic mastery
updates and adaptive feedback remain incomplete.

## A7.14 AI Explainer and Tutor Integration

### A7.14.1 Original AI explainer

- 36 assertions passed.
- Nine simulated provider response scenarios.
- Original explainer fallback and prompt verified.
- Truncated and blocked responses rejected.
- Internal thought content excluded.
- Timeout and malformed JSON handling verified.
- 91 backend Python files scanned.
- Zero original explainer backend references.
- LLM_API_KEY absent in tested environment.
- GEMINI_API_KEY configured.
- Backend configured model: gemini-flash-lite-latest.
- Original hardcoded model: gemini-3.6-flash.
- Original Python-specific prompt confirmed.
- No external API requests.

### A7.14.2 Backend Gemini provider

- 110 assertions passed.
- Request construction and history sanitization verified.
- Retry handling and simulated recovery verified.
- Missing key and network failures handled.
- Five separate response integrity probes:
  MAX_TOKENS accepted.
  SAFETY with visible text accepted.
  Missing finishReason accepted.
  Malformed top-level response raised AttributeError.
  Null candidate raised AttributeError.
- No external API requests.

### A7.14.3 AI tutor service and HTTP integration

- 184 assertions passed.
- Eight learners inspected.
- Four stored conversations and 14 stored messages inspected.
- All four existing conversations belong to learner 11.
- Seven learning context scenarios.
- 34 HTTP requests.
- Conversation ownership and foreign request rejection.
- New conversation and follow-up preparation verified.
- Provider error mapping verified.
- Simulated commit failure and rollback verified.
- Successful chat persistence and deletion remained mocked.
- No external API requests.
- Database unchanged.

A7.14 total: 330 passed, zero failed.

## A7.15.1 Final Original Module Reconciliation

- Three assertions passed.
- 33 original Python files.
- 26 substantive original modules.
- 91 backend Python files.
- Nine directly imported original modules.
- Ten indirectly reachable original modules.
- Seven unconnected original modules.
- Mapping matches original A4 inventory.
- No database connections or external API requests.

### Directly connected original modules

1. ai_engine.learner_analysis.analysis_pipeline
2. ai_engine.learner_analysis.knowledge_gap
3. ai_engine.learner_analysis.progress_tracking
4. ai_engine.recommendation.adaptive_learning
5. ai_engine.recommendation.plan_adapter
6. ai_engine.recommendation.study_planner
7. assessment.scoring.exam_manager
8. assessment.scoring.initial_assessment
9. assessment.scoring.targeted_revision

### Indirectly connected original modules

1. ai_engine.common.course_config
2. ai_engine.common.schemas
3. ai_engine.learner_analysis.mastery
4. ai_engine.learner_analysis.performance_analysis
5. ai_engine.recommendation.adapter
6. ai_engine.recommendation.config
7. ai_engine.recommendation.reason_text
8. ai_engine.recommendation.topic_recommender
9. assessment.question_management.loader
10. assessment.scoring.evaluator

### Unconnected original modules

1. ai_engine.learner_analysis.diagnostic_report
2. ai_engine.learner_analysis.diagnostic_workflow
3. ai_engine.learner_analysis.profile
4. ai_engine.llm.ai_explainer
5. assessment.question_management.validator
6. assessment.scoring.quiz_generator
7. assessment.scoring.score_quiz

Indirect integration is valid for helper modules.
Static import reachability does not prove complete runtime
correctness or successful persistence.

## Additional findings AUD-052 through AUD-063

### AUD-052: Stale pending quiz recommendations

A pending quiz recommendation can remain after average quiz
performance reaches the 60 to below 80 range where the rule
does not generate a recommendation.
Confirmed synthetically. No matching live cases found.

### AUD-053: Learning recommendation automatic completion

A pending learning recommendation can be marked completed
when no learning materials exist for its topic.
Confirmed synthetically. No matching live cases found.

### AUD-054: Examination context integrity

Six malformed examination payload probes exposed issues:
duplicate details, unknown details, invalid correctness flags,
duplicate assigned IDs, unknown stages and malformed latest
attempts preventing fallback to older valid attempts.

### AUD-055: Rule recommendation course scope

Rule generation does not restrict its queries to current
enrollment or selected course.
113 of 138 simulated recommendations were outside enrollment.
Intended recommendation scope requires team agreement.

### AUD-056: Accepted recommendation duplication

Two accepted AI study-plan recommendations share the same
learner, course, topic and recommendation type.
Existing records 41 and 47, learner 11, Java, topic 170.
Current generation reuses pending recommendations only.
Exact historical origin is not established.

### AUD-057: Recommendation transition validation

Five superseded recommendations could be routed back to pending.
Current service assigns the requested valid public status
without checking the previous status.
Lifecycle policy decision required.
HTTP mutation probes were mocked.

### AUD-058: Unknown topic in analysis snapshot

The backend accepted synthetic previous analysis JSON
containing an unknown topic.
Defensive snapshot validation is missing.
Both existing live snapshots were valid.

### AUD-059: Incomplete revision question snapshot

Revision attempts preserve question identifiers and topic
mappings but not immutable question content or answer keys.
Future scoring against changed question banks could be unsafe.
Existing attempt 1 confirmed identifier-only storage.

### AUD-060: Missing unique revision answer constraint

No database uniqueness constraint exists for
(attempt_id, question_id).
Zero existing duplicate answers.
Future submission must enforce duplicate-answer prevention.

### AUD-061: Duplicate assigned revision questions

Malformed internal revision output containing duplicate question
IDs was accepted by the start service.
Normal original generator tests produced no duplicates.

### AUD-062: Unverified Gemini completion status

Backend Gemini provider accepted simulated MAX_TOKENS,
SAFETY and missing finishReason responses containing text.
Original explainer has stricter finishReason handling.

### AUD-063: Malformed provider response exceptions

Malformed top-level JSON array and null candidate caused
unhandled AttributeError exceptions.
Controlled provider error conversion needs improvement.
Actual HTTP 500 consequence was not directly tested.

## Updates to existing findings

- AUD-006: Original explainer has Python-specific prompt,
  silent fallback and absent LLM_API_KEY in tested environment.
- AUD-016: Original explainer is still unconnected.
  Separate conversational tutor is connected.
- AUD-019: Targeted revision submission remains unimplemented.
  Only preview and start routes exist.
- AUD-037: Foreign learner identity in synthetic snapshot JSON
  accepted by actual backend adaptive integration.
- AUD-038: Foreign course identity in synthetic snapshot JSON
  accepted and generated misleading adaptive change messages.
- AUD-039: Budget-only allocation change remains unreported
  in adaptive change messages.
- Earlier mastery, progress, assessment, curriculum metadata,
  transaction and dependency findings remain unresolved unless
  specifically documented as corrected.

## Remaining project roadmap

### A8: Real persistence and feedback verification

Use controlled, isolated test records or a dedicated test
database. Preserve all existing learner records.

Verify actual database writes, persisted assessment results,
mastery updates, recommendation synchronization, snapshots,
transaction rollback, conversation persistence and deletion.

Perform a controlled live Gemini provider test using a
synthetic educational question and no private learner data.

Do not interpret mocked commits as verified persistence.

### A9: Defect corrections and policy reconciliation

Review all 63 recorded findings, distinguish confirmed defects
from design decisions and synthetic integrity risks, and
resolve conflicts with the original AI/ML team.

Reconcile mastery, progress, examination eligibility,
recommendation scope, lifecycle and transaction policies.

Preserve original algorithms unless changes are justified
and explicitly agreed.

### A10: Complete targeted revision

Implement submission, scoring, answer feedback, immutable
question snapshots, duplicate protection, atomic mastery
updates and adaptive feedback.

Safely address existing legacy revision attempt 1.

### A11: Remaining original AI/ML integrations

Integrate or reconcile the seven unconnected modules.
Helper modules do not require separate endpoints.

### A12: Frontend integration

Connect and verify the frontend against finalized backend
contracts and personalized learning behavior.

### A13: End-to-end and regression verification

Verify complete learner journeys, persistence, failure handling,
all supported courses and continuous personalized feedback.

## Working rules

- One focused step at a time.
- Provide complete copy-paste PowerShell scripts.
- Avoid unnecessary repeated exhaustive tests.
- Preserve existing learner data.
- Never expose API keys or credentials.
- Distinguish source inspection, standalone tests, mocked
  integration, live reads and actual persisted behavior.
- Do not declare functionality complete without evidence.
- Update this persistent audit document at major checkpoints.

## Next continuation step

A8.1: Establish a safe, isolated database persistence testing
strategy before executing any new database write tests.

A7.15.2 is a documentation checkpoint, not an additional
application assertion suite.

<!-- END_LEARNOVA_A7_FINAL_CHECKPOINT_V1 -->



---

## A8.11 - Actual Persistence Audit Checkpoint

Date: 2026-12-03
Status: A8 technical verification completed.
Next stage: A9 - Backend corrections and regression testing.

### A8.1-A8.2: Isolated persistence environment

- Original configured database: neondb.
- Isolated database: learnova_integration_test.
- Original migration revision: f5bbf00917ba.
- Isolated migration revision: a8d064c2e901.
- Original migration chain contained 21 revisions.
- AUD-064 identified missing migration coverage for
  diagnostic_assessments and exam_attempts.
- Added corrective migration:
  backend/migrations/versions/a8d064c2e901_restore_assessment_tables.py
- Isolated migration applied successfully.
- Original and isolated databases had 22 matching tables after repair.
- Schema comparison found zero missing tables, extra tables,
  or structural differences.
- Original database migration revision was not changed.
- Full fresh-chain and production adoption verification remain pending.
- Imported the original curriculum through the existing importer.
- Imported 3 categories, 12 courses, 192 topics, 192 quizzes,
  and 1152 questions.
- Prepared 48 existing Python learning materials.
- Created three synthetic learners, profiles and initial enrollments.
- No original learner records were copied.
- Environment file remained unchanged.

### A8.3: Diagnostic assessment persistence

A8.3.1: 417/417 assertions passed.
A8.3.2: 187/187 assertions passed.

Three actual diagnostic assessments submitted:

- Learner A / Python: 6/24, 25%, beginner.
- Learner B / Java: 12/24, 50%, intermediate.
- Learner C / Machine Learning: 24/24, 100%, advanced.

Created 48 topic mastery records.
Foreign and duplicate submissions rejected.
Original AI knowledge-gap analysis consumed persisted mastery.
Initial targeted revision workload: 69 questions.

AUD-011 reproduced:
Combined mastery completion was 18.75%, 37.5%, and 100%,
while AI progress reported 0% for all three learners.
All 48 diagnostically assessed topics were omitted from the
initial quiz-derived assessed-topic counts.

### A8.4: Quiz persistence and AI feedback

A8.4.1: 305/305 assertions passed.
A8.4.2: 72/72 assertions passed.

Six actual quiz attempts and 36 answers persisted.

Python variables:
- Quiz percentages: 33.33%, 100%, 0%.
- Final combined mastery: 22.22%.

Java basics_syntax:
- Quiz percentages: 100%, 50%.
- Final combined mastery: 62.5%.

Machine Learning PCA:
- Quiz percentage: 50%.
- Combined mastery: 75%.

Repeated attempts, answer reviews, running averages, diagnostic
preservation, invalid submission protection, and ownership verified.

Targeted revision workload decreased from 69 to 66 questions.
AUD-011 reproduced again using combined diagnostic and quiz mastery.

### A8.5: Actual stage examination progression

A8.5.1: 294/294 assertions passed.
A8.5.2: 62/62 assertions passed.

Machine Learning examination history:

- Stage 1 easy: 24/30, 80%, passed.
- Stage 2 medium attempt 1: 3/30, 10%, failed.
- Stage 2 medium attempt 2: 18/30, 60%, passed.
- Stage 3 hard: 12/16, 75%, passed.

The failed medium examination included only three submitted
answers and 27 skipped questions. Current backend correctly
used the complete denominator, mitigating AUD-002 on this path.

Stage prerequisites and mastery thresholds verified.
Foreign and duplicate submissions rejected.
A genuine additional PCA quiz scored 100%.
PCA combined mastery increased from 75% to 87.5%.
All 16 topics reached the 80% mastery threshold.
Stage 3 unlocked and passed.

Historical invalid exam evidence and standalone partial-answer
scoring concerns remain unresolved.

### A8.6: Recommendation and snapshot persistence

A8.6.1: 290/290 assertions passed.
A8.6.2: 830/830 assertions passed.

Three initial AI study plans persisted:

- Python: 85/90 minutes, 3 recommendations.
- Java: 60/60 minutes, 3 recommendations.
- Machine Learning: 120/120 minutes, 6 recommendations.

Created 12 AI recommendations and 3 analysis snapshots.

Machine Learning examination performance covered 16 topics
and reduced 8 planning scores under the existing minimum-score
merge policy. The resulting plan differed from the plan without
exam inputs. Stored TopicMastery records were unchanged.

Rule-based recommendation generation created 49 records:
1 quiz recommendation and 48 learning-progress recommendations.

Regeneration reused all 17 pending Python rule recommendations.
Original AI recommendations remained unchanged.

AUD-055 reproduced through actual persistence:
32 of 49 rule recommendations were outside enrolled courses.
Java and Machine Learning learners each received 16 Python
learning recommendations while not enrolled in Python.

### A8.7: Adaptive learning and recommendation lifecycle

A8.7.1: 120/120 assertions passed.
A8.7.2: 50/50 assertions passed.

A perfect Python loops quiz increased mastery from 0% to 50%.

Adaptive regeneration:
- Loops changed from relearn to revise.
- Lists removed and recommendation ID 3 superseded.
- Existing recommendation IDs 1 and 2 reused.
- Variables and strings added as IDs 62 and 63.
- Five adaptive change messages generated.
- Updated analysis snapshot persisted.

Actual acceptance, completion, dismissal, foreign status
protection, and invalid status validation verified.

AUD-056 reproduced:
Accepted recommendation ID 1 and pending recommendation ID 64
coexist for the same Python loops AI study-plan topic.

AUD-057 reproduced:
Superseded recommendation ID 3 was reactivated through PATCH.
Subsequent regeneration superseded it again.

Unchanged analysis regeneration produced no adaptive messages.

### A8.8: Targeted revision creation

A8.8.1: 808/808 assertions passed.

Created two actual revision attempts:

- ID 1: learner A, Python, 13 topics, 39 questions.
- ID 2: learner B, Java, 9 topics, 27 questions.

Both attempts remain in_progress.
Machine Learning required no revision under combined mastery.
All 66 questions verified against the original question bank.
Question mapping, difficulty selection, and answer protection verified.

AUD-019 reconfirmed: no revision submission endpoint.
AUD-059 reconfirmed: identifier-only assigned question storage.
AUD-060 and AUD-061 remain existing findings.

Revision submission, scoring, and mastery feedback remain
scheduled for A10.

### A8.9: AI tutor and live Gemini

A8.9.1: 76/76 assertions passed.
A8.9.2: 23/23 assertions passed.

Controlled provider testing verified:
- Actual conversation and message persistence.
- Chronological follow-up history and context retention.
- Foreign read, reply and deletion rejection.
- Invalid context protection.
- Provider failures returned HTTP 503 or 502 without partial writes.
- Actual conversation and associated message deletion.

Live configured Gemini model: gemini-flash-lite-latest.

Two actual successful Gemini exchanges.
Synthetic example label LOOP-7319 recalled correctly.
Both Python educational responses were correct.
Live conversation ID 3 and four messages persisted.

Final tutor inventory: 2 conversations and 8 messages.
No mocked database commits.
Environment unchanged.

Original ai_explainer integration remains unresolved.
AUD-006, AUD-016, AUD-062 and AUD-063 remain open.

### A8.10: Transaction integrity

A8.10.1: 34/34 assertions passed.
A8.10.2: 78/78 assertions passed.

Seven controlled PostgreSQL failure scenarios.
SQLSTATE 22012 used for deliberate database error injection.

Complete rollback verified for:
1. First quiz persistence transaction.
2. Diagnostic submission and mastery changes.
3. Examination submission.
4. AI recommendation and snapshot persistence.
5. Targeted revision creation.
6. AI tutor conversation and message persistence.

AUD-018 reproduced through actual database failure:
- Quiz submission returned HTTP 500.
- Quiz attempt ID 10 remained committed.
- Six associated answers remained committed.
- Quiz score was 0%.
- Python conditions mastery remained 100%.
- Expected mastery after successful update was 50%.
- Overall quiz submission was not atomic.

Preserve attempt ID 10 as controlled inconsistency evidence.

Additional successful quiz-only mastery verification:
- Learner A enrolled in Java through the actual enrollment API.
- Java basics_syntax quiz scored 4/6, or 66.67%.
- Mastery ID 49 created with diagnostic_score=None.
- Quiz-only mastery and quiz_score_sum both 66.67%.
- Quiz attempt counter equals 1.

Intentional additional test state:
- One pending diagnostic assessment.
- One pending Stage 3 examination.
- Java AI recommendation ID 4 accepted.
- Learner A enrolled in both Python and Java.
- Learner A selected profile course remains Python.

All five additional controlled rollback cases preserved their
pre-failure records exactly.

### Final isolated database inventory

| Record type | Count |
|---|---:|
| Users | 3 |
| Learner profiles | 3 |
| Course enrollments | 4 |
| Diagnostic assessments | 4 |
| Quiz attempts | 10 |
| Quiz answers | 60 |
| Topic mastery | 49 |
| Examination attempts | 5 |
| Recommendations | 64 |
| Learner analysis snapshots | 5 |
| Targeted revision attempts | 2 |
| Targeted revision answers | 0 |
| AI conversations | 2 |
| AI messages | 8 |

### Counted A8 verification totals

| Stage | Passed | Failed assertions |
|---|---:|---:|
| A8.3 Diagnostic assessment | 604 | 0 |
| A8.4 Quiz and mastery | 377 | 0 |
| A8.5 Stage examinations | 356 | 0 |
| A8.6 Recommendations | 1120 | 0 |
| A8.7 Adaptive learning | 170 | 0 |
| A8.8 Targeted revision | 808 | 0 |
| A8.9 AI tutor | 99 | 0 |
| A8.10 Transaction integrity | 112 | 0 |
| Total | 3646 | 0 |

A8.3-A8.10 executed 157 backend HTTP requests.
Environment preparation checks are recorded separately.

### Cumulative audit totals

- Executed assertions: 420524.
- Passed assertions: 420502.
- Historical failed assertions: 22.
- Historical data-related failures: 17.
- Corrected historical audit-harness failures: 5.
- Recorded audit findings: 64.

AUD-064 corrective migration verified on isolated database.
Production migration adoption remains pending.

Successful audit assertions do not imply that all findings
are resolved. Known defects were deliberately reproduced and
recorded separately from harness assertion failures.

### Remaining limitations

- Concurrent submission and uniqueness enforcement.
- Connection loss during commit and post-commit response failures.
- Comprehensive fresh migration-chain verification.
- Historical data reconciliation.
- Original AI modules not yet integrated.
- Complete targeted revision submission workflow.
- Full frontend and end-to-end integration testing.

### Next implementation roadmap

A9: Correct verified defects and perform regression testing.
A10: Complete targeted revision submission and mastery feedback.
A11: Complete remaining original AI/ML module integration.
A12: Frontend integration verification and corrections.
A13: Final end-to-end system verification.

Do not discard existing audit evidence or modify original
database records without a separately verified migration
or reconciliation procedure.

A8 STATUS: TECHNICAL AUDIT COMPLETE.
NEXT STEP: A9.1 - Prioritized backend correction plan.


---

## A9.5.11 - AI-only recommendation checkpoint

Recorded UTC: 2026-12-03T13:13:10.965859+00:00

### Architecture decision

The user selected the original AI recommendation engine
as the sole recommendation generation engine.

The independent legacy rule-based generator was removed.
Both POST /recommendations/generate and
POST /recommendations/generate-study-plan now use the
same authenticated AI generation handler.

The original AI algorithms were not modified during
the AI-only migration.

### Completed stages

- A9.5.1: Recommendation source inspection.
- A9.5.2-3: Superseded lifecycle protection and regression.
- A9.5.4-5: Rule recommendation enrollment protection.
- A9.5.6-7B: Stale recommendation and completion corrections.
- A9.5.8-9C: Shared canonical recommendation lifecycle.
- A9.5.10A-C: Architecture and dependency inspection.
- A9.5.10D: AI-only source migration, 64 static checks.
- A9.5.10E: Enrollment and completion protection,
  64 static checks.
- A9.5.10F: Authenticated AI-only backend regression,
  669 of 669 assertions passed.
- A9.5.11: Consolidated source verification and
  permanent audit checkpoint.

### A9.5.10F recorded runtime evidence

Source: User-provided terminal execution output.

- Assertions executed: 669.
- Assertions passed: 669.
- Assertions failed: 0.
- Completed scenarios: 8.
- HTTP requests: 31, including unauthenticated tests.
- Successful AI plan generations: 4.
- Stable canonical recommendation IDs: 62, 63, 1, 2.
- Verified learner daily budget: 90 minutes.
- Injected genuine PostgreSQL failures: 1.
- Database tables restored: 22 of 22.
- Original database connections: 0.
- Permanent table-row modifications: 0.
- Backend source modifications during regression: 0.
- Original AI source modifications during regression: 0.
- Environment modifications: 0.

The two generation endpoints reused canonical active
recommendations and preserved accepted status.

Active legacy recommendations belonging to the generating
learner were superseded without deleting historical records.

Enrollment rejection returned HTTP 400.
Missing profile rejection returned HTTP 404.
Reserved manual creation returned HTTP 409.
Foreign recommendation access returned HTTP 404.
Legacy reactivation returned HTTP 409.

Completing all three materials of the tested topic did
not automatically complete its accepted AI recommendation.
This scenario used the actual backend service directly.

The injected PostgreSQL snapshot persistence failure
returned HTTP 500 and rolled back recommendation and
snapshot changes. A subsequent generation succeeded.

### Finding status updates

These updates supersede earlier status descriptions
without removing historical findings or evidence.

| Finding | Updated status |
|---|---|
| AUD-020 | AI-only backend migration implemented and authenticated regression verified; frontend integration pending |
| AUD-052 | Original stale-rule correction verified; legacy generator subsequently retired |
| AUD-053 | Original completion correction verified; AI activity completion decoupled from material completion |
| AUD-055 | Rule enrollment protection previously verified; AI selected-course enrollment protection now verified |
| AUD-056 | Canonical sequential AI generation verified; concurrent generation and database uniqueness pending |
| AUD-057 | Superseded status protection verified; legacy activation protection additionally verified |

### Latest cumulative audit totals

| Metric | Total |
|---|---:|
| Runtime assertions executed | 445681 |
| Runtime assertions passed | 445659 |
| Historical failures | 22 |
| A9 assertions passed | 25157 |
| Recorded findings | 64 |

Static verification checks are tracked separately.

### Remaining limitations

- Frontend AI study-plan presentation and ordering
  have not been verified.
- Legacy records are retired when the owning learner
  successfully generates an AI plan; global historical
  reconciliation has not been executed.
- Existing AI recommendations after unenrollment
  require separate lifecycle review.
- Concurrent generation and database uniqueness
  remain outside the verified sequential scope.
- Automatic activity-specific completion remains
  deferred. Explicit completion is supported.
- PostgreSQL sequence counters may advance despite
  restoration of all table rows.
- Production database adoption remains pending.
- A9.5.11 is a static checkpoint, not an additional
  authenticated runtime regression.

### Next stage

A9.6 - Adaptive learning and study-plan snapshot validation.

Priority findings: AUD-035, AUD-036, AUD-037,
AUD-038, AUD-039 and AUD-058.

### Verified recommendation source hashes

- `services/ai_study_plan_service.py`: `C8348A5AFCCE989CDF0C8EA02CDF74E010A3757B04BA088861B23A60AEF8FC4E`
- `services/learning_progress_service.py`: `3F5C5402270FCA21DD6785B32ECD61EDAF69C51EED603949E1D73FB112671F5A`
- `services/recommendation_service.py`: `67AB5F9F05C28BDE8931CFD558A2A8DE809A430CC1DDCF0A9EBB905D5FC569B5`
- `routers/recommendation.py`: `33DEA4E7275BACE24CCF377DE2FCEFF3B1158784B998E08AB0DAC5824948173A`
- `services/recommendation_lifecycle.py`: `69791CE56024C92DAFE176A9262F06006BF3BE90F23085F7DD549AC32F249E84`



---

## A9.6 - Adaptive Learning and Snapshot Integrity Checkpoint

Checkpoint recorded: 2026-12-03T19:28:05

Status: CORRECTED AND REGRESSION VERIFIED WITHIN TESTED SCOPE

### A9.6 scope

- AUD-035: Minimum topic allocation.
- AUD-036: Unsafe study-duration conversion.
- AUD-037: Cross-learner adaptation.
- AUD-038: Cross-course adaptation.
- AUD-039: Missing allocation-only change reporting.
- AUD-058: Invalid historical analysis snapshots.

### Source inspection and defect reproduction

A9.6.1 inspected the adaptive recommendation engine,
backend study-plan service, snapshot model, persistence
workflow, curriculum mapping and related source contracts.

A9.6.2A completed 464/464 standalone assertions.
It reproduced minimum-allocation, duration-conversion,
learner-isolation, course-isolation and allocation-reporting
defects.

A9.6.2B completed 472/472 reported assertions across
12 authenticated scenarios and 13 HTTP requests.

Malformed historical JSON could be accepted, influence
adaptation or produce HTTP 400/500 responses.

Database row-level learner/course filtering was already
effective. Invalid identity inside JSON was a separate
validation defect, not evidence of unauthorized row access.

### A9.6.3 - Minimum topic allocation

File: ai_engine/recommendation/study_planner.py

Corrected the minimum allocation calculation so included
topics receive at least the configured 10-minute minimum,
without exceeding the remaining daily budget.

Preserved the original recommendation ordering,
diagnostic activity policy, explanation generation and
remaining-budget accounting.

### A9.6.4 - Study-duration validation

File: ai_engine/recommendation/plan_adapter.py

Replaced unsafe integer conversion with explicit
duration validation.

Rejects invalid duration types and values, including
Boolean values, fractional durations and out-of-range
backend study budgets.

Preserves supported integer-string compatibility and
the backend's current 1-1440 minute range.

The wider profile-schema range reconciliation remains
open under AUD-007.

### A9.6.5 - Adaptive engine correction

File: ai_engine/recommendation/adaptive_learning.py

Added learner identity and course compatibility checks
before comparing historical and current study plans.

Preserved normalized course compatibility.

Added explicit reporting when an existing recommended
topic's allocated study time changes.

Preserved mastery-improvement, mastery-decrease,
first-assessment and activity-transition reporting.

### A9.6.6 - Historical snapshot validation and recovery

File: backend/app/services/ai_study_plan_service.py

Validates historical snapshot structure, learner identity,
course identity, study duration, topic identifiers and
mastery evidence before adaptive use.

Historical snapshot selection remains scoped to the
authenticated learner and selected course.

Invalid historical snapshots are skipped rather than
permanently deleted or rewritten.

The latest valid historical snapshot is used when available.
If no valid history exists, a fresh AI plan is generated.

Current generated analysis is validated before persistence.

The original AI planner remains the recommendation engine.

### A9.6.7 - Standalone runtime regression

Assertions executed: 6828
Assertions passed: 6828
Assertions failed: 0

Completed scenarios: 728
Actual curriculum courses: 12
Actual curriculum topics: 192

Scenario coverage:

- Synthetic allocation: 360
- Multi-topic budget: 11
- Actual curriculum: 108
- Invalid duration: 48
- Valid duration: 26
- Duration defaults: 4
- Learner isolation: 4
- Course isolation: 4
- Course normalization: 4
- Allocation reporting: 40
- Mastery adaptation: 7
- Valid snapshots: 33
- Invalid snapshots: 79

No database or authenticated HTTP integration is inferred
from these standalone and isolated validator results.

The assertion total is taken from the completed regression
summary; the available terminal excerpt begins partway
through the duration tests.

### A9.6.8 - Authenticated backend regression

Assertions executed: 768
Assertions passed: 768
Assertions failed: 0
Authenticated HTTP requests: 18
Completed scenarios: 17

The uploaded output contained exactly 768 PASS lines
and zero FAIL lines.

Endpoint:
POST /recommendations/generate-study-plan

Actual FastAPI application, authenticated learner,
original AI functions and isolated PostgreSQL were used.

All 17 scenarios returned HTTP 200:

| Scenario | Coverage | Result |
|---|---|---|
| B01 | Valid historical snapshot | PASS |
| B02 | Unknown topic | PASS |
| B03 | Foreign learner JSON identity | PASS |
| B04 | Foreign course JSON identity | PASS |
| B05 | Mastery score above 100 | PASS |
| B06 | Negative duration | PASS |
| B07 | Missing learner identity | PASS |
| B08 | Missing course identity | PASS |
| B09 | Invalid topics container | PASS |
| B10 | Invalid JSON root | PASS |
| B11 | Foreign learner database row | PASS |
| B12 | Foreign course database row | PASS |
| B13 | Multiple consecutive invalid snapshots | PASS |
| B14 | Only invalid historical snapshots | PASS |
| B15 | No historical snapshots | PASS |
| B16 | Increased daily study duration | PASS |
| B17 | Decreased daily study duration | PASS |

B01-B13 produced the expected historical mastery change:
Topic 'variables' mastery improved from 0 to 22.22.

B14 and B15 generated fresh plans with empty adaptive
change lists.

B16 compared a historical 10-minute budget with the
current 90-minute budget:

- Variables allocation increased from 10 to 15 minutes.
- Functions added with activity relearn.
- Loops added with activity revise.
- Strings added with activity relearn.

B17 compared a historical 180-minute budget with the
current 90-minute budget:

- Functions allocation decreased from 30 to 25 minutes.
- Dictionaries removed from the current plan.
- Exception handling removed from the current plan.
- Lists removed from the current plan.
- Tuples and sets removed from the current plan.

Removed recommendations do not represent curriculum
deletion.

Each scenario verified correct learner/course scope,
budget compliance, generated count, unique topic cards,
historical snapshot preservation, exactly one new valid
snapshot and unchanged unrelated database rows.

All 22 database tables were restored after each scenario
and after final transaction rollback.

Original database connections: 0.

No backend, original AI, frontend, environment or
permanent audit modifications occurred during A9.6.8.

### Finding status updates

| Finding | Status | Verification |
|---|---|---|
| AUD-035 | Corrected within tested scope | A9.6.7 |
| AUD-036 | Corrected within tested scope | A9.6.7 |
| AUD-037 | Corrected within tested scope | A9.6.7 and A9.6.8 |
| AUD-038 | Corrected within tested scope | A9.6.7 and A9.6.8 |
| AUD-039 | Corrected within tested scope | A9.6.7 and A9.6.8 B16-B17 |
| AUD-058 | Corrected within tested scope | A9.6.7 and A9.6.8 B01-B15 |

### Final verified source hashes

| Source | SHA256 |
|---|---|
| ai_engine/recommendation/study_planner.py | `069CEDD2A83FC8B460340124E780375224B478EFF367B96FE0FBCE1E44B18BB0` |
| ai_engine/recommendation/plan_adapter.py | `4309D4ABE110C6755D7BCD002A391427FEBCE6DEFBB8914207A7D46A7F768587` |
| ai_engine/recommendation/adaptive_learning.py | `B6DA2D80ED9E18A02EC035976A011C762843F4C95C772865FE6FDAC701D86933` |
| ai_engine/recommendation/adapter.py | `5EB5A5F4B189136EA907A440BBA9AC25BFF7A54BC076FA05B9E0B890F5B9D9E6` |
| backend/app/services/ai_study_plan_service.py | `A060EC51F69F6B65058ED814BBF754A6960552EE683E6BE92F2EA1231A5B36B3` |


### Cumulative runtime assertion accounting

| Stage | Passed | Failed |
|---|---:|---:|
| A9.6.2A | 464 | 0 |
| A9.6.2B | 472 | 0 |
| A9.6.7 | 6828 | 0 |
| A9.6.8 | 768 | 0 |
| A9.6 total | 8532 | 0 |

A9.6 authenticated HTTP requests: 31
A9 cumulative runtime assertions passed: 33689

Cumulative runtime assertions executed: 454213
Cumulative runtime assertions passed: 454191
Historical failed assertions: 22
Total recorded findings: 64

Defect reproduction assertions are successful checks
of observed defects, not evidence that those defects
were already corrected.

Static inspection and source-integrity checks are tracked
separately from cumulative runtime assertions.

### Remaining limitations

- Production deployment has not been verified.
- Authenticated A9.6.8 coverage used learner A's Python
  course; standalone curriculum coverage included all
  12 courses.
- Concurrent recommendation generation and snapshot
  selection remain unverified.
- PostgreSQL sequence counters may advance despite
  transactional row restoration.
- Historical malformed snapshots are preserved, not repaired.
- Historical mastery and exam reconciliation remains pending.
- Profile duration range reconciliation remains pending.
- Frontend rendering of adaptive changes remains pending.
- The original AI integration graph requires final review.
- This checkpoint does not establish full project readiness.

### Next stage

A9.7 - Curriculum, prerequisites, dataset and importer validation.

Initial finding scope:
AUD-003, AUD-004, AUD-021 through AUD-032.

Begin with read-only inspection of current curriculum,
metadata, prerequisite graphs, CSV/JSON contracts,
validation logic, import behavior and learning materials.

Do not modify datasets or database records before
the relevant source contracts and discrepancies
have been verified.



---

## A9.7.11 - Curriculum Integration Checkpoint

### Objective

Preserve the original AIML algorithms while ensuring
consistent curriculum, assessment and backend integration.

### Verified results

- A9.7.3: Working-directory-independent curriculum paths.
- A9.7.4B: Missing metadata fails explicitly instead of
  silently returning Python-only fallback topics.
- A9.7.5D: Curriculum JSON and AIML CSV prerequisites aligned.
- A9.7.6: Duplicate question identifiers and malformed
  prerequisite graphs rejected.
- A9.7.7C2: Original curriculum validator connected
  to the backend importer.
- A9.7.7D: Existing curriculum synchronization implemented
  without deleting historical assessment records.
- A9.7.7E: 13,714 runtime assertions passed.
  Existing identifiers preserved, synchronization verified,
  repeated imports idempotent within tested scope.
- A9.7.7F: 327 runtime assertions passed.
  Missing question recovery and transaction rollback verified.
- A9.7.8B2: 4,575 runtime assertions passed.
  420 actual curriculum study-plan scenarios verified.
- A9.7.9B: 470 mixed verification checks passed.
  60 planner scenarios passed across all 12 courses.
- A9.7.10: 4,340 mixed consistency checks passed.
  136 Python sources compiled.
  242 protected files unchanged.

### Curriculum baseline

- Courses: 12
- Topics: 192
- Assessment questions: 1152
- Questions per topic: 6
- Difficulty distribution per topic: 3 easy, 2 medium, 1 hard
- Learning materials: 48
- Python topics with materials: 16
- Other courses without materials: 11

### Finding status

- AUD003: Corrected; standalone verification passed.
- AUD004: Corrected; curriculum path verification passed.
- AUD017: Importer validation gate implemented and tested.
  Residual source-binding concern remains.
- AUD021: Corrected and verified.
- AUD022: Corrected and verified.
- AUD023: Corrected and verified.
- AUD024: Corrected within tested validator scope.
- AUD025: Corrected and verified.
- AUD026: Personalization metadata coverage limitation.
  Enhancement deferred; existing functionality preserved.
- AUD027: Estimated study-duration quality limitation.
  Enhancement deferred.
- AUD028: Existing curriculum synchronization verified.
- AUD029: Validation gate implemented.
  Residual source-binding concern remains.
- AUD030: Prerequisite validation connected to importer.
- AUD031: Python-only learning material coverage documented.
  Additional content development deferred.
- AUD032: Assessment working-directory issue corrected.

### Remaining limitations

- Registry and importer discovery currently agree.
  Importer does not explicitly enforce identical source paths
  under deliberately mismatched registry configurations.
- Importer concurrency and broader legacy reconciliation
  remain outside verified scope.
- External learning material URLs were not verified.
- A9.7.9B did not exercise authenticated progress updates.
- A9.7.10 inspected importer source rather than executing
  a new database import.
- Isolated database rollback tests do not guarantee
  restoration of PostgreSQL sequence counters.
- Production database migration adoption remains pending.
- Mixed static and runtime checks must not be combined
  into the cumulative runtime assertion count.
- Complete AIML-to-backend integration is not yet certified.

### Scope decision

Do not expand learning material datasets or redesign
working recommendation algorithms during integration.

Prioritize remaining functional integration gaps,
input contracts, provider handling, transaction integrity,
targeted revision submission and final end-to-end acceptance.

### Next stage

A9.8 - Learner profile and input contract integration.



## A9.8.7 - Profile and Input Contract Checkpoint

Recorded: 2026-12-04T23:56:25.183508

Backend Git HEAD: dba7f7b8595f1223cbb8f1267de6b87db798d10d

### Scope

Profile validation, backend/AIML identity contracts,
mastery score validation, password hashing dependency,
quiz service validation and authenticated regression.

### Discovery and reproduction

- A9.8.1: targeted profile and configuration audit.
- A9.8.2: 332 reported runtime assertions;
  identity, duration, null update and score defects examined.
- A9.8.5A: 21 complete sources, 9 consumer files,
  23 consumer references and 120 protected files.

### Verified corrections

- AUD005: outgoing adapter rejects invalid learner IDs.
  Incoming backend adapter requires explicit positive
  user_id and no longer falls back to profile ID or
  learner_01. Ordinary ASCII numeric strings remain valid.
  Standalone symbolic AIML identifiers remain supported
  outside the backend adapter.

- AUD007: original profile validator duration range
  aligned from 10-480 to 1-1440 minutes.
  Shared constants and general planner budget behavior
  remain unchanged, including zero-budget support.

- AUD015: original profile validator compatibility
  verified across 12 courses and three learner levels.
  Direct backend runtime adoption remains pending.
  Existing backend level normalization preserved.

- AUD033: pwdlib[argon2]==0.3.1 declared in requirements.
  Installed Argon2id hashing and verification passed.
  Clean-environment installation remains pending.

- AUD034: legacy maintenance script correction deferred.
  Hardcoded identifiers remain a known maintenance risk.
  Neither maintenance script was executed or modified.

- AUD040: four mandatory profile fields reject explicit
  null PATCH values. Omission remains supported.
  Runtime validation is stricter than the unchanged
  nullable generated schema for these fields.

- AUD041: boolean and invalid integer profile inputs
  rejected. Nullable optional course_id preserved.

- AUD043: direct quiz service validates selected_option
  against A, B, C and D before creating attempts.
  All 4096 six-answer combinations passed simulated tests.
  Actual HTTP and direct service regression passed.

- AUD044: incoming mastery scores validated before
  conversion. Boolean, numeric string, non-finite and
  out-of-range scores rejected. None remains unassessed.
  Valid authenticated study plan generation passed.

### Reported correction and regression results

| Stage | Runtime | Static | Combined |
|---|---:|---:|---:|
| A9.8.3B | 20222 | 13 | 20235 |
| A9.8.4 | 1093 | 51 | 1144 |
| A9.8.5B | 15810 | 195 | 16005 |
| A9.8.5C | 10747 | 194 | 10941 |
| A9.8.5D | 29462 | 192 | 29654 |
| A9.8.6 | 261 | 194 | 455 |
| Subtotal | 77595 | 839 | 78434 |

Subtotal covers the six listed stages only.
Counts are taken from successful terminal reports.
They are not independent test-case counts or full
project cumulative totals.

### Authenticated A9.8.6 regression

- 42 HTTP requests, 261 runtime assertions.
- 17 invalid profile PATCH requests rejected.
- Eight valid duration values accepted.
- Optional nullable course ID behavior preserved.
- Seven invalid quiz options rejected by HTTP validation.
- Two invalid question assignment cases rejected.
- Five direct invalid service calls rejected.
- Valid quiz scored 6/6 and persisted six answer rows.
- Topic mastery updated; unrelated tables unchanged.
- Authenticated AI study plan generation succeeded.
- Snapshot ownership and course verified.
- Historical snapshots and foreign recommendations preserved.
- Three unauthenticated requests rejected.
- All 22 isolated database table contents restored.
- One verified isolated database connection.
- Zero original database connections.

### Corrected source SHA256 checkpoints

- `ai_engine/learner_analysis/profile.py`
  SHA256: `239308F471C7442A24502E6A682341380752C7AE00C810885FFEA0A45743BE62`
- `ai_engine/recommendation/plan_adapter.py`
  SHA256: `0B50C8DCE939C1B8C64512D8AD13040F333A39AB29DBB6B15930C47EBAE0DD75`
- `backend/app/schemas/learner_profile.py`
  SHA256: `0BA63499C67443C372BAF4BC63C2CE87C55289FF24E8E50C2BBF6EDF81409497`
- `backend/app/services/quiz_attempt_service.py`
  SHA256: `B72BDEDF299561FD6B1DD4F0520C280212CA69E1D2C6059A3D1C417C8D979788`
- `backend/requirements.txt`
  SHA256: `CBDB171FF2EC4935152CA76B3DAF8512FAC5D2D0428AE2B92ADD4C47D9890778`

### Safety and remaining limitations

- Verified source backups retained.
- No Git commits, pushes, branch merges or stash changes
  during the A9.8 correction and regression stages.
- No frontend or environment file modifications.
- A9.8.5D transaction failure tests were simulated.
- A9.8.6 used actual isolated PostgreSQL transactions,
  but did not inject a new PostgreSQL transaction failure.
- Database table restoration does not imply restoration
  of PostgreSQL sequence counters.
- AUD015 direct validator adoption remains pending.
- AUD033 clean dependency installation remains pending.
- AUD034 maintenance scripts remain deferred.
- AUD044 correction is verified at the adapter boundary;
  malformed persisted mastery was not injected via HTTP.
- Frontend and full end-to-end integration remain pending.

### Next stage

A9.9 - AI provider integration and response handling.
Focus: AUD006, AUD016, AUD062 and AUD063.

A9.8 checkpoint status: COMPLETED WITH DOCUMENTED LIMITATIONS.


---

## A9.9.6 - AI Provider Integration Checkpoint

Recorded: 2026-12-05T00:45:43

### Scope and evidence

A9.9 inspected the original AIML explainer and the
backend conversational AI provider, reproduced their
defects, applied targeted corrections, and verified
the corrected backend through authenticated HTTP
requests against the isolated PostgreSQL database.

All runtime figures below are recorded from successful
terminal summaries supplied by the developer.
A9.9.6 verifies their arithmetic and current file
checkpoints; it does not rerun those runtime tests.

### Successful substages

| Stage | Static | Runtime | Combined | Simulated provider requests |
|---|---:|---:|---:|---:|
| A9.9.2 | 233 | 345 | 578 | 140 |
| A9.9.3B | 246 | 2629 | 2875 | 1054 |
| A9.9.4 | 293 | 2698 | 2991 | 610 |
| A9.9.5B | 283 | 430 | 713 | 85 |
| Total | 1055 | 6102 | 7157 | 1889 |

A9.9.1 was a source-discovery stage:
116 Python sources compiled, two provider modules,
four consumer files, and 223 protected files examined.
Its discovery checks are excluded from the table.

A9.9.6 checkpoint checks are also excluded from the
above historical runtime and static totals.

### A9.9.2 - Defect reproduction

- Seven valid response scenarios verified.
- Forty-five invalid response scenarios examined.
- Twelve unsafe non-STOP finish reasons accepted
  by the original backend provider.
- Fourteen uncontrolled malformed-response errors.
- Sixteen controlled malformed-response errors.
- Original explainer ignored GEMINI_API_KEY when
  LLM_API_KEY was absent.
- Original explainer ignored GEMINI_MODEL.
- Original explanation prompt was Python-specific.
- Existing retry, payload, history and deterministic
  fallback contracts were examined.
- No source changes or real provider requests.

### A9.9.3B - Backend provider correction

Modified: backend/app/services/ai_provider.py

Original SHA256:
25022B2B6C16732E33E53E4FE94282F5933B67DD832548BBEFB19EF1B784F490

Corrected SHA256:
6398D194551DED44448C22C5D556C7CE8B15AD71F459D0470B9622F03DFFC7ED

- Require a valid response root, candidates list,
  first candidate, content object and parts list.
- Require finishReason to equal STOP.
- Reject incomplete and malformed responses through
  AIProviderUnavailable.
- Preserve visible-text filtering and first-candidate
  selection behavior.
- Preserve request payload, history, retry policy
  and public function interface.
- 270 valid compatibility scenarios verified.
- 384 invalid response scenarios rejected.
- 116 Python sources compiled.
- 223 protected files verified.

Original source backups:

- ai_provider.py.A9.9.3.20261205_000703_980702.bak
- ai_provider.py.A9.9.3B.20261205_001638_414212.bak

### A9.9.4 - Original AIML explainer alignment

Modified: ai_engine/llm/ai_explainer.py

Original SHA256:
0BF5A1104343DFD76FD8F9ABBA58BAAE4F69B1436EBFDD3CD5523BD475D960F7

Corrected SHA256:
BAD795242F53B134780E434ABF963CE9DA59B6DCF6F8B60D4D9DE66FD244C9A3

- GEMINI_API_KEY is the primary API key.
- LLM_API_KEY remains a legacy fallback.
- GEMINI_MODEL controls model selection.
- Model default aligned with the existing backend.
- Course-independent educational tutor prompt.
- Explicit malformed-response validation.
- STOP finish-reason requirement preserved.
- Original deterministic fallback preserved.
- Public function signatures preserved.
- Standalone module remains independent of FastAPI
  and backend database services.
- Original generation settings and timeout argument
  preserved.
- 140 configuration scenarios.
- 72 valid response scenarios.
- 398 invalid response scenarios rejected.
- 296 deterministic fallback scenarios verified.
- Twelve course prompt categories examined.
- 266 protected files verified.
- 116 Python sources compiled.

Original source backup:

- ai_explainer.py.A9.9.4.20261205_001849_288271.bak

### A9.9.5B - Authenticated HTTP regression

Actual components exercised:

- FastAPI application.
- Authentication and authorization.
- Tutor router and tutor service.
- Corrected backend provider response parser.
- SQLAlchemy persistence.
- Isolated PostgreSQL database.

Only the external Gemini HTTP transport was simulated.

Database: learnova_integration_test
Migration revision: a8d064c2e901

Results:

- 89 HTTP requests.
- Three successful tutor generation scenarios.
- 68 provider failure scenarios.
- 85 simulated provider requests.
- All four tutor endpoints protected.
- Missing and mismatched learning context rejected.
- New conversation and follow-up persistence verified.
- Conversation ownership protection verified.
- Foreign reads, continuation and deletion rejected.
- Conversation context changes rejected.
- Invalid finish reasons returned HTTP 503.
- Malformed responses returned HTTP 503.
- Provider HTTP errors and network failures handled.
- Missing API key handled without a provider request.
- Failed generation left all table contents unchanged.
- Successful generation recovered after failures.
- History ownership and message ordering verified.
- Only the selected owned conversation and its six
  messages were deleted.
- All 22 database table contents restored.
- One isolated database connection.
- Zero original database connections.
- 268 protected files unchanged.

PostgreSQL sequences may have advanced despite
restoration of table contents.

### Interrupted executions and harness limitations

A9.9.3:
The correction passed candidate testing but the final
Git subprocess failed because the synthetic test
environment removed required process configuration.
The original source was restored. A9.9.3B verified
the rollback and corrected the harness using an
absolute Git executable and preserved environment.

A9.9.5:
The test harness incorrectly referenced a nonexistent
topics.sequence_order column. Execution stopped
before authenticated tutor tests or test-data writes.
No database schema correction was required.

A9.9.5B:
The SQL query was corrected to order by id.
The PowerShell reverse-replacement verification
reported a false mismatch because the replacement
text also existed elsewhere in the script.
Subsequent pasted commands continued execution.
The Python regression independently completed its
source, isolation, HTTP and restoration checks.

The failed wrapper verification is not counted as
a successful check. Interrupted A9.9.3 and A9.9.5
executions are excluded from cumulative totals.

### Finding disposition

AUD006:
Configuration and course-specific prompt mismatch
corrected and verified in standalone offline tests.
Live explanation quality and consumer integration
remain pending.

AUD016:
Shared configuration contract verified. The original
explainer and conversational tutor retain independent
feature responsibilities. Full original explainer
consumer integration remains pending.

AUD062:
Unsafe non-STOP response acceptance corrected.
Provider-level and authenticated HTTP regression
verified using simulated external responses.

AUD063:
Malformed-response uncontrolled errors corrected.
Provider-level and authenticated HTTP regression
verified using simulated external responses.

### Remaining limitations

- No live Gemini calls were made during A9.9.
- Live model availability and generation-setting
  compatibility remain unverified.
- Actual AI-generated explanation quality remains
  unverified.
- Original AIML explainer consumer integration into
  the backend learning workflow remains pending.
- Concurrent tutor requests were not tested.
- Genuine PostgreSQL failure injection was not
  performed for tutor persistence in A9.9.
- Provider failure atomicity does not establish
  every database transaction failure contract.
- Frontend tutor behavior remains pending.
- Production database migration adoption and
  historical consistency work remain pending.

### Safety and scope

Only two application source files were corrected
during the successful A9.9 correction substages.

No environment files modified.
No package installations.
No real provider API calls.
No original database connections during A9.9.5B.
No Git commits, pushes or branch merges.

The tutor service and router source files remained
unchanged.

### Next integration stage

A9.10 - Database constraints, migration safety,
concurrency and historical consistency.

Relevant unresolved findings include AUD002,
AUD018/AUD042 residual transaction contracts,
AUD045, AUD046, AUD050, AUD051, AUD060 and AUD064.

Begin with read-only inspection of actual models,
migration history and isolated database constraints.
Do not modify production data, run maintenance
cleanup scripts, or apply migrations to the original
database without separate authorization.

A9.9 provider correction and offline authenticated
regression scope is complete. This is not a claim
of complete Learnova integration or production
readiness.



---

## A9.10 - Database Integrity and Concurrency Integration

### Scope and verification status

A9.10.1 through A9.10.5 completed within the
isolated database and recorded regression scope.

The original database `neondb` was not connected
to or modified during these isolated tests.
The application environment file remained unchanged.

The database used for actual integration tests was:

- Database: `learnova_integration_test`
- Installed revision: `d7a2f9c4b610`
- Public tables: 22
- Indexes: 70
- Constraints: 194
- Active AI recommendation duplicate groups: 0
- Incomplete active AI recommendation scopes: 0

### A9.10.1 and A9.10.2 - Database and historical audit

- Inspected model definitions, actual database tables,
  migration history, transaction boundaries and writers.
- Identified missing composite uniqueness protections.
- Reviewed historical quiz, diagnostic, mastery and exam evidence.
- No historical records were automatically deleted or repaired.
- Historical evidence in the original database remains
  separately outstanding.

### A9.10.3 - Assessment uniqueness

Installed isolated Alembic revision `c4e81b7d920a`,
with parent `a8d064c2e901`.

Four composite unique constraints:

| Table | Unique columns |
|---|---|
| topic_mastery | user_id, topic_id |
| quiz_answers | attempt_id, question_id |
| targeted_revision_answers | attempt_id, question_id |
| exam_attempts | user_id, course_id, stage, attempt_number |

The migration performs preflight checks before DDL.
Existing rows were preserved during migration application.
Actual PostgreSQL uniqueness violations and rollback
behavior were verified.

Topic sequence uniqueness remains deferred until its
importer and reordering semantics are fully established.

### A9.10.4 - Transaction concurrency

Shared PostgreSQL transaction-level learner advisory lock:
namespace `1279607117`.

Mastery and diagnostic corrections:

- Serialize mastery updates per learner.
- Refresh ORM state before updating evidence.
- Preserve highest diagnostic score.
- Preserve independent quiz running count and score sum.
- Preserve equal weighting when both evidence types exist.
- Reject duplicate diagnostic submission after a fresh read.
- Maintain caller-owned transactions where required.

Exam corrections:

- Serialize exam creation and submission per learner.
- Allocate attempt numbers using scoped maximum plus one.
- Protect submitted attempts from stale duplicate submission.
- Expand transaction rollback coverage.
- Preserve existing assessment generation and scoring.

Recommendation corrections:

- Serialize AI plan generation before learner evidence reads.
- Serialize recommendation status transitions.
- Refresh owned recommendation state after locking.
- Preserve accepted-first canonical selection.
- Reject stale superseded record reactivation.
- Reject activation when another active AI record exists
  for the same learner, course and topic.
- Preserve existing AI planning and adaptation calls.
- Both generation endpoints use the protected AI service.

### Actual concurrency evidence

- A9.10.4D: 24 genuine mastery concurrency pairs,
  with 24 observed advisory lock waits.
- A9.10.4E4A: actual exam service concurrency.
- A9.10.4E4B3: actual diagnostic and quiz service concurrency.
- A9.10.4E5B: 19 authenticated ASGI HTTP requests,
  four observed contention pairs, and no dependency overrides.
- A9.10.4F1: reproduced four active duplicate recommendation
  groups and stale superseded status reactivation.
- A9.10.4F2: corrected three recommendation service files;
  160 offline transition scenarios passed.
- A9.10.4F3: two observed PostgreSQL contention pairs;
  both AI generation calls reused canonical identifiers.
- A9.10.4F4: 17 authenticated ASGI HTTP requests,
  two observed contention pairs and one retirement-related
  HTTP lock waiter.

The above concurrency tests preceded the second uniqueness
migration. Post-migration integration was tested sequentially.

### A9.10.5 - Historical reconciliation

Verified isolated historical quiz evidence:

- 12 quiz attempts consistent with current answer keys.
- Four stored diagnostic result structures valid.
- Five historical submitted exams passed current validator.
- No missing mastery keys or diagnostic score discrepancies.
- One inconsistent mastery record and one active AI
  recommendation duplicate group identified.

Committed historical corrections in isolated database:

1. Mastery row ID 6, learner 1, topic 178:
   historical quiz attempt ID 10 was not reflected
   in the stored mastery count.
   Quiz count corrected from 0 to 1.
   Quiz score sum remains 0.
   Diagnostic score remains 100.
   Combined mastery corrected from 100 to 50.

2. Recommendation ID 64 retired as superseded.
   Canonical recommendation ID 1 preserved.
   No historical recommendation deleted.

Assessment evidence and historical timestamps were preserved.

### Recommendation uniqueness migration

Revision: `d7a2f9c4b610`
Parent: `c4e81b7d920a`

Partial unique index:
`uq_recommendations_active_ai_scope`

Unique columns:
`user_id, course_id, topic_id`

Predicate:

```sql
recommendation_type = 'ai_study_plan'
AND status IN ('pending', 'accepted')
```

Check constraint:
`ck_recommendations_active_ai_scope`

Active AI recommendation records must have non-null
learner, course and topic scope.

The migration refuses unresolved duplicates or incomplete
active AI scope before installing DDL.
No fixture-specific historical repairs are embedded
in the migration itself.

Actual migration application:

- Dirty baseline preflight rejection verified.
- Historical repairs and migration committed atomically.
- Five genuine constraint violation scenarios rejected.
- Actual downgrade function rehearsed and rolled back.
- Independent physical connection verified committed state.
- All 22 tables preserved.
- No historical assessment rows modified.
- No historical records deleted.

### Post-migration integrated regression

A9.10.5D executed 13 authenticated ASGI HTTP requests.

The repaired mastery record was exercised through a perfect
retake of quiz 178:

| Field | Repaired baseline | Retake | Restored baseline |
|---|---:|---:|---:|
| Quiz attempts | 1 | 2 | 1 |
| Quiz score sum | 0 | 100 | 0 |
| Diagnostic score | 100 | 100 | 100 |
| Combined mastery | 50 | 75 | 50 |

Both AI generation endpoints succeeded after the quiz.
Canonical recommendation identities remained consistent.
Historical duplicate reactivation returned HTTP 409.
Foreign quiz review access returned HTTP 404.
Diagnostic and examination submissions succeeded.
Duplicate submissions returned HTTP 400.

The regression used a rollback-controlled database dependency
with actual authentication. All temporary row changes were
rolled back. An independent connection verified the restored
repaired baseline and preserved schema.

### Existing audit finding updates

| Finding | Updated evidence |
|---|---|
| AUD-018 | Quiz/mastery atomicity and concurrent update protection verified in isolated testing. |
| AUD-042 | Rollback and mastery transaction protection verified. |
| AUD-045 | One isolated historical mastery inconsistency repaired; original database reconciliation pending. |
| AUD-046 | Composite mastery uniqueness installed and tested in isolated database. |
| AUD-050 | Exam attempt uniqueness, numbering and concurrent HTTP submission protection verified. |
| AUD-051 | Five isolated historical exams pass current validator; original historical exam evidence remains pending. |
| AUD-056 | Active AI canonical reuse, concurrent duplicate prevention and isolated database uniqueness verified. |
| AUD-057 | Stale superseded recommendation reactivation blocked through actual service and HTTP tests. |
| AUD-060 | Targeted revision answer uniqueness installed in isolated database; full submission workflow remains pending. |
| AUD-064 | Isolated migration chain advanced; original database deployment remains pending. |

### Remaining limitations

- Original database migrations and historical reconciliation
  have not been performed.
- Historical quiz validation uses current question-bank keys.
- Diagnostic evidence was structurally reviewed rather
  than independently rescored from historical answer evidence.
- Actual Alembic migration runtime was exercised using
  a guarded connection rather than normal CLI deployment
  through the project migration environment.
- Downgrade function execution was tested transactionally,
  not as a committed revision downgrade.
- HTTP tests used in-process ASGI requests, not a live
  network server.
- Concurrent profile edits and enrollment changes have
  not been included in the recommendation locking scope.
- Direct database writes outside the services are not
  protected by advisory locks unless callers cooperate.
- New database uniqueness protection was tested directly;
  post-migration application HTTP regression was sequential.
- Topic sequence uniqueness remains deferred.
- Recommendation generation after mastery change succeeded,
  but the individual planning decision attributable to that
  changed mastery value was not independently established.
- PostgreSQL sequences may advance even when test rows
  and transactional DDL are rolled back.
- No production deployment or full end-to-end readiness
  claim is made.

### Remaining integration work

- A9.11: final focused backend integration regression.
- A10: targeted revision submission, immutable assessment
  snapshots, scoring, ownership, duplicate submission,
  transaction rollback and concurrency.
- A11: remaining original AI module integration and policy
  reconciliation.
- A12: frontend integration.
- A13: complete end-to-end verification.


### A9.10 accepted execution ledger

| Stage | Static | Runtime | Mixed | Total |
|---|---:|---:|---:|---:|
| Through A9.10.4E4A | 4803 | 14847 | 62 | 19712 |
| A9.10.4E4B3 | 0 | 0 | 145 | 145 |
| A9.10.4E5B | 0 | 0 | 104 | 104 |
| A9.10.4F1 | 0 | 0 | 69 | 69 |
| A9.10.4F2 | 422 | 1945 | 0 | 2367 |
| A9.10.4F3 | 0 | 0 | 106 | 106 |
| A9.10.4F4 | 0 | 0 | 121 | 121 |
| A9.10.5A | 0 | 0 | 129 | 129 |
| A9.10.5B | 0 | 0 | 466 | 466 |
| A9.10.5C | 0 | 0 | 237 | 237 |
| A9.10.5D | 0 | 0 | 181 | 181 |
| Total | 5225 | 16792 | 1620 | 23637 |


These counts represent successful assertions and checks,
not distinct test cases or code coverage percentages.

The earlier aggregate is carried forward from the accepted
execution ledger. It is not a newly executed test suite.
Mixed checks are not silently reclassified as runtime tests.
Interrupted executions are excluded.

### Verified source checkpoints

- `backend/app/services/topic_mastery_service.py`
  - SHA256: `4619667E00A91EFD9EAD457243AE1F4D226253A22F15B12EC2A8BFDAD2CAC908`
- `backend/app/services/diagnostic_assessment_service.py`
  - SHA256: `7449A5DABC53AB8826BE516C3474C5D916B01F52795ACF75ED6BFCE256C0D4D4`
- `backend/app/services/exam_service.py`
  - SHA256: `45D53467A01AC119BAA470170A592EA7E56E5D8AABD2E81176A11C82A7E70821`
- `backend/app/services/quiz_attempt_service.py`
  - SHA256: `B72BDEDF299561FD6B1DD4F0520C280212CA69E1D2C6059A3D1C417C8D979788`
- `backend/app/services/ai_study_plan_service.py`
  - SHA256: `5ABD20286EBF1EDD656F403B870F02C8DE069095F7BD3D5D407EAF01A3954BD1`
- `backend/app/services/recommendation_lifecycle.py`
  - SHA256: `4B273102111370C1A0348BB5939BEA7D0C0E5E1C2142F39686B7CAF50C740611`
- `backend/app/services/recommendation_service.py`
  - SHA256: `5C12D97E6053C019AEEB4998A0F21A3DA9A364B15E887478599E2423C8D8F38B`
- `backend/app/models/recommendation.py`
  - SHA256: `1185CB5D09DB56DB484750CCC391E982B98B326D90784E73C26785B4B02B98D8`
- `backend/app/models/topic_mastery.py`
  - SHA256: `65D33AAC6E941C5C0DA7C18BF3FE392596CB3E73D7D2D2A131B94519A63C9045`
- `backend/app/models/quiz_answer.py`
  - SHA256: `8FCE0C602BAC279F6D4081D8DF780EF1CF901796505F94E7F305A806A70D97AD`
- `backend/app/models/targeted_revision_answer.py`
  - SHA256: `4D9F94256BC5E89B818FCB06C467577EEF665A84D06F0453AA00ACEB81534911`
- `backend/app/models/exam_attempt.py`
  - SHA256: `D268F549BEEA21A323DE3F2783D3810052DA58E15948F89501852C4944C234B1`
- `backend/migrations/versions/c4e81b7d920a_enforce_assessment_uniqueness.py`
  - SHA256: `3C513007FC3EDA10C9A73EF90B5E30A86ED6872AC3D72DCD8D8446D34580AF87`
- `backend/migrations/versions/d7a2f9c4b610_enforce_active_ai_recommendation_uniqueness.py`
  - SHA256: `F218CC1FB33BB2D09087BD23704A9A7EDC87D66903CD7D59165054592B7CE305`

### Verified supporting reports

All listed reports were verified against their previously accepted exact SHA256 checksums. Older exports without standalone STATUS markers were identified separately and checked for explicit failure markers. This archival verification does not constitute a new execution of those tests.

- A9.10.3C: `LEARNOVA_A9_10_3C_MIGRATION_APPLICATION_20261205_212903_685261.txt`
  - SHA256: `070F6B65A94CE07C4609A456ECAFB153305F52D894FB353669F5983BE2AB5195`
- A9.10.4C2: `LEARNOVA_A9_10_4C2_MASTERY_CORRECTION_20261205_213959_183153.txt`
  - SHA256: `3030FE922825CD88AB951DB8AC9AEE75A205E47B92919B41F58D440E08929E4F`
- A9.10.4D: `LEARNOVA_A9_10_4D_CONCURRENCY_REGRESSION_20261205_214214_597949.txt`
  - SHA256: `8F862DFA544E4626F8867024640505A41241277341445BB86D8ACDEE966AD686`
- A9.10.4E3B: `LEARNOVA_A9_10_4E3B_EXAM_CORRECTION_20261205_215458_993157.txt`
  - SHA256: `25D3818C36F74B3098DF6C1F3C5293A17388E993B42CECAAEF7DC94C75CDFBD0`
- A9.10.4E4A: `LEARNOVA_A9_10_4E4A_EXAM_REGRESSION_20261205_215811_172331.txt`
  - SHA256: `A924D99222E30C90F6BA3FF683446CDD247F15325F91EDF29461E514DBF5A79E`
- A9.10.4E4B3: `LEARNOVA_A9_10_4E4B3_ASSESSMENT_REGRESSION_20261205_220442_126090.txt`
  - SHA256: `E3EAF6E5F98DD74BA6401234F17CD44DD7CC12612B6662D8C80C252EFE0F9D41`
- A9.10.4E5B: `LEARNOVA_A9_10_4E5B_HTTP_CONCURRENCY_20261205_221208_354093.txt`
  - SHA256: `37FCE665AB9089CBD5D84E5AC54198DEF5179C8A35B10DA07EF3DAC0F53E3C7B`
- A9.10.4F1: `LEARNOVA_A9_10_4F1_RECOMMENDATION_RACE_20261205_221714_150408.txt`
  - SHA256: `29B84984DDADF76133F447AD8024C9967EB0A631446BED25032FB84C33861D21`
- A9.10.4F2: `LEARNOVA_A9_10_4F2_RECOMMENDATION_CORRECTION_20261205_222205_544250.txt`
  - SHA256: `771449B4DE1FD30432CDED992B43D3ADE780AE58572E4ADADF19515E0499D50D`
- A9.10.4F3: `LEARNOVA_A9_10_4F3_RECOMMENDATION_REGRESSION_20261205_222558_674509.txt`
  - SHA256: `3D7302ADC61E1D4D39EDD626D77FEF114BAD292C9DAFE408E98015F9CBE1F456`
- A9.10.4F4: `LEARNOVA_A9_10_4F4_HTTP_REGRESSION_20261205_223032_779391.txt`
  - SHA256: `C156C927221241EBF44215854F821079DC9199C88FD376414EAAE8D8030A629E`
- A9.10.5A: `LEARNOVA_A9_10_5A_RECONCILIATION_20261205_223717_834877.txt`
  - SHA256: `C7D0A6245854EACB78E1B52CA1C2FD3D2228CADC3642AC17BDF7C7390CAF8FE2`
- A9.10.5B: `LEARNOVA_A9_10_5B_MIGRATION_PREPARATION_20261205_224204_830858.txt`
  - SHA256: `31A321891E256AF4BC24A45DD38CE2125C692B1CF774CB23738AB551CCFC85B8`
- A9.10.5C: `LEARNOVA_A9_10_5C_MIGRATION_APPLICATION_20261205_224552_511815.txt`
  - SHA256: `8254A6F8505178B116F740A9D2ADD86C702E2B0E982A5E6D94C2BEFABFCD14C0`
- A9.10.5D: `LEARNOVA_A9_10_5D_INTEGRATED_REGRESSION_20261205_225203_349841.txt`
  - SHA256: `74BB247B6D56F113C280D16C8B3BF919B583451791127B15AD172FB521AFB691`

### Verified database baseline artifact

- File: `LEARNOVA_A9_10_5D_VERIFIED_BASELINE_20261205_225203_349841.json`
- SHA256: `47AAEFECC8C52450CBE6FDCD0D2F89D5FAFFFE5BEC399591D9014465699F0D17`
- Database: `learnova_integration_test`
- Revision: `d7a2f9c4b610`
- Table fingerprints: 22
- Indexes: 70
- Constraints: 194
- Historical repairs preserved.

### Resume checkpoint

Next: **A9.11 - Final focused backend integration regression**.


---

## A9.11 - Focused backend integration regression

Acceptance date: 2026-12-06.

Status: SUCCESS within the isolated sequential runtime scope.

Verified 566 combined checks, 20 authenticated ASGI HTTP requests,
5 actual AI generation requests, 9 actual planner calls,
5 exam-context calls, and 786 guarded SQL statements.

Verified actual quiz improvement propagated into combined mastery
and the original AI study planner. Learner profile duration changes
altered study-time allocation. Switching Python to Java and back
preserved learner/course scope and historical analysis snapshots.

Material completion did not automatically complete AI recommendations.
Explicit recommendation completion remained supported. Superseded
recommendations could not be reactivated.

All 22 database table snapshots and installed schema objects were
restored. The original database was not accessed.

A9.10 accepted checks: 23,888.
A9.11 accepted checks: 566.
Combined A9.10 and A9.11 checks: 24,454.

## A10 - Targeted revision implementation and integration

<!-- LEARNOVA_A10_PERMANENT_ACCEPTANCE_20261206 -->

Acceptance date: 2026-12-06.

Status: IMPLEMENTED AND VERIFIED within the documented backend
runtime, isolated PostgreSQL and concurrency scopes.

### A10.1 and A10.2 - Source and defect verification

The original targeted revision generator and start endpoint
were present, but submission functionality was absent.

Historical revision attempts contained identifier-only assignments
without immutable answer keys, options, question text or explanations.

Six malformed submission schema cases were accepted before correction.

A controlled duplicate generator fixture demonstrated that duplicate
assigned question identifiers could be persisted.

An unenrolled course request returned HTTP 200 in the tested
pre-correction case. This did not establish foreign learner
information disclosure.

### A10.3 - Immutable question snapshots

New revision attempts store twelve fields for every question:

- snapshot_version
- question_id
- source_topic_id
- topic_id
- question
- option_a
- option_b
- option_c
- option_d
- difficulty
- correct
- explanation

The private snapshot version is 1.

Public preview and start responses retain seven question fields,
excluding private answer keys, explanations and internal metadata.

Assignment validation enforces learner/course scope, enrollment,
topic mapping, complete denominators and globally unique question IDs
within an attempt.

Malformed assignments are rejected rather than silently repaired.

Actual runtime regression rejected 40 malformed assignment endpoint
scenarios and verified four enrollment rejections.

Complete snapshots were verified against actual generator output.
A later changed generator fixture did not mutate earlier snapshots.

A genuine PostgreSQL failure after INSERT was rolled back.

No-revision generation creates no empty attempt.

Snapshot immutability is enforced by application behavior, not a
database trigger prohibiting arbitrary direct SQL changes.

### A10.4 - Submission, scoring and feedback

Implemented authenticated endpoint:

POST /targeted-revision/{attempt_id}/submit

Submission accepts a list of question_id and selected_option values.

Valid answer options are a, b, c and d, with uppercase input
normalized to lowercase.

Duplicate submitted identifiers, invalid answer options and
unassigned questions are rejected.

Ownership violations return HTTP 404. Unenrolled submissions return
HTTP 403. Invalid lifecycle states and unsupported stored snapshots
return HTTP 409. Invalid payload schemas return HTTP 422.
Unassigned question submissions return HTTP 400.

Scoring uses the original versioned question snapshot only.

All assigned questions remain in the scoring denominator.
Skipped questions receive no marks and produce no fabricated
selected_option records.

Persisted answer rows represent actual submitted choices.

Feedback contains overall score, per-topic score, answered and
skipped counts, question-level correctness, correct choices and
stored explanations.

The submission transaction acquires the shared learner advisory
transaction lock before reading fresh attempt state. It also locks
the attempt row.

Answers, final score, submitted status and timestamps are
persisted atomically.

The original snapshot remains unchanged.

Historical identifier-only attempts are retained but cannot be
submitted. A fresh attempt is required.

The existing database answer uniqueness constraint is:

uq_revision_answers_attempt_question

A10.4A verified 729 offline scoring combinations, 45 invalid-input
scenarios and 19 simulated transaction scenarios.

A10.4B verified seven actual successful submissions, 36 rejected
submission scenarios, 183 persisted answer rows and 294 feedback
question records.

Perfect, incorrect, partial, mixed, empty and snapshot-only
submission behavior was verified.

A single correct answer among 42 assigned questions scored 2.38%.

Genuine PostgreSQL failure rollback and database uniqueness
enforcement were verified using SQLSTATE 22012 and 23505.

The same attempt could be successfully submitted after the
injected database failure was rolled back.

### A10.5 - Revision evidence and adaptive planning

Academic mastery remains authoritative for ordinary assessment
records, academic progress and exam eligibility.

Revision evidence is stored separately and reconstructed from
submitted attempts, immutable snapshots and actual answer rows.

Invalid snapshots, foreign scope, invalid answer choices,
inconsistent correctness, inconsistent overall scores and
invalid timestamps are excluded.

The latest valid submitted revision is selected independently
for each topic, ordered by submission timestamp and attempt ID.

Invalid newer evidence cannot displace older valid evidence.

Revision evidence must be newer than existing academic assessment
evidence to influence that topic's planning score. Unknown academic
assessment timestamps are handled conservatively.

Equal timestamps favor academic evidence.

When valid eligible revision evidence and academic mastery both exist:

planning_score = 0.5 * academic_mastery + 0.5 * revision_score

When no academic mastery exists, valid eligible revision evidence
may supply the planning score.

When no eligible revision exists, academic planning behavior
is preserved.

Empty submitted revisions contribute zero-score evidence.

The 50:50 blend is a newly selected configurable planning policy.
It is not an original AI algorithm or an empirically calibrated
educational mastery model.

Learner analysis preserves the existing mastery fields and adds:

- planning_mastery
- planning_knowledge_gaps
- revision_evidence

The actual AI study planner consumes revision-adjusted scores.
Existing conservative exam-score restrictions remain in effect.

The original targeted revision generator receives planning mastery,
while its question selection algorithm and weak-topic threshold
remain unchanged.

Ordinary quiz counts, diagnostic scores and academic mastery rows
are not rewritten by revision submissions.

A10.5B verified 766 offline evidence scenarios and 345 offline
planning scenarios.

A10.5C verified 19 actual HTTP requests, six original planner
executions and four original revision generator executions.

The tested Python learner initially required revision in 14 topics.
After a perfect revision submission, eight topics remained.
A later poor revision submission restored the count to 14 topics.

Actual planning scores changed with revision performance while
academic mastery, academic progress and exam eligibility remained
unchanged during revision submissions.

A subsequent ordinary quiz invalidated older revision evidence
only for its own topic.

Corrupted newest revision evidence was excluded and older valid
evidence recovered.

Learner and course isolation were verified.

### A10.6 - Actual transaction concurrency

The first A10.6 script failed during Python parsing because of
an invalid placeholder. It did not execute and made no database,
application source or Git modifications.

A10.6B corrected that script.

Actual PostgreSQL lock contention was observed for two scenarios.

Scenario 1:
Two simultaneous authenticated submissions targeted attempt 19.
Both waiting request workers were directly observed through
PostgreSQL blocking relationships.

Exactly one request succeeded with HTTP 200.
The competing request returned HTTP 409.

The winning attempt scored 42/42.
Exactly one complete answer set persisted.

Scenario 2:
Submission of attempt 20 acquired the learner transaction lock.
A concurrent study-plan generation request was observed waiting.

Submission committed with HTTP 200.
The waiting generation request completed with HTTP 200.

The actual planner received the latest committed revision-adjusted
evidence. The persisted analysis snapshot matched the observed
planner input exactly.

A repeated submission was rejected, and subsequent acquisition
of the learner advisory lock verified lock release.

Authentication and database dependencies were not overridden.
Pass-through observers and synchronization wrappers did not
replace AI algorithm outputs.

Cleanup removed:

- 84 temporary revision answers
- 2 temporary revision attempts
- 1 temporary analysis snapshot
- 3 temporary recommendations

Nineteen existing recommendation records were restored exactly.

All 22 database tables matched the repaired baseline before
cleanup commit and during independent post-cleanup verification.

All 70 indexes and 194 constraints were preserved.

Database sequences may have advanced.

### Finding disposition

AUD-019:
Missing targeted revision submission - corrected and verified.

AUD-059:
Identifier-only revision snapshots - corrected for new attempts.
Historical incomplete attempts are preserved and rejected on
submission. Historical backfill was not performed.

AUD-060:
Revision answer uniqueness - installed during A9 migration
verification and verified again through actual database rejection.

AUD-061:
Duplicate assigned revision question identifiers - corrected
and verified through controlled malformed assignments.

Additional enrollment enforcement:
Preview, start and submission enforce learner enrollment.

Additional revision evidence integration:
Implemented as separate planning evidence, without changing
ordinary academic mastery writers.

### Accepted verification ledger

Counts represent assertion checks, compilation checks and runtime
verifications. They do not represent independent test cases.

| Stage | Checks | Scope |
|---|---:|---|
| A10.1 | 35 | Source and database audit |
| A10.2 | 209 | Runtime defect reproduction |
| A10.3A | 550 | Source implementation and offline tests |
| A10.3B | 685 | Actual snapshot and enrollment regression |
| A10.4A | 29030 | Source implementation and offline scoring |
| A10.4B | 2815 | Actual submission and scoring regression |
| A10.5A | 44 | Evidence consumer source audit |
| A10.5B | 11509 | Evidence integration and offline policy tests |
| A10.5C | 345 | Actual AI adaptation regression |
| A10.6B | 411 | Actual PostgreSQL concurrency regression |
| Total before A10.7 | 45633 | Combined verification checks |


### Archived verification evidence

The following archived reports were SHA256-verified before
appending this acceptance record.

- A9.11: `LEARNOVA_A9_11_FOCUSED_INTEGRATION_20261206_135917_071833.txt`
  - SHA256: `E26C0E6D48100B7457AAFDD798566D0987EB72BF2FA157D4E19DC758F398B332`
- A10.1: `LEARNOVA_A10_1_TARGETED_REVISION_SOURCE_20261206_140545_010074.txt`
  - SHA256: `CD2F374A0E30E31E9758320E6B7EC37993802C0FEE5182EEE5BD24CDBDFC6866`
- A10.2: `LEARNOVA_A10_2_REVISION_CONTRACT_20261206_141159_091063.txt`
  - SHA256: `6DFF1631AEDC2ECBAB1BACCC298B7B6B01DC860FB6ED6EAA7C243063B546D430`
- A10.3A: `LEARNOVA_A10_3A_SNAPSHOT_CORRECTION_20261206_144357_606058.txt`
  - SHA256: `5B7E040A52E5791012B892405BA15072A6BBD61ED6971381C22C34D840CB15BF`
- A10.3B: `LEARNOVA_A10_3B_SNAPSHOT_REGRESSION_20261206_144829_784941.txt`
  - SHA256: `AF8F5B4B38B169F2D67265A4375035FE0C5875D966CA5CBCB2EBA6AD0549B867`
- A10.4A: `LEARNOVA_A10_4A_SUBMISSION_IMPLEMENTATION_20261206_145737_183518.txt`
  - SHA256: `440C806235554D9B7418505686DA006AA0097E40BC0D3FACF90EDE027FFFD0B5`
- A10.4B: `LEARNOVA_A10_4B_SUBMISSION_REGRESSION_20261206_150211_762485.txt`
  - SHA256: `93F383FADFAA47724B05EE5171D9A4369E6A067CDC4C419423301050887BE0DF`
- A10.5A: `LEARNOVA_A10_5A_REVISION_EVIDENCE_AUDIT_20261206_151412_772989.txt`
  - SHA256: `95960075C75C4E65430ADFBEB7B4C4860F0542797B1C0A86B28F70B2B24D642A`
- A10.5B: `LEARNOVA_A10_5B_REVISION_EVIDENCE_IMPLEMENTATION_20261206_153837_450773.txt`
  - SHA256: `1CBC88C4ED4A229EAEDE40557A5AF191AE204B4DC1EDBC1C7B22FEF34F00B83E`
- A10.5C: `LEARNOVA_A10_5C_ADAPTATION_REGRESSION_20261206_154332_316499.txt`
  - SHA256: `2BBA5BD062AB6D9DAD5D8D089B836570F4D8C825A8F320C53AF8CF4238886556`
- A10.6B: `LEARNOVA_A10_6B_CONCURRENCY_20261206_155501_883546.txt`
  - SHA256: `C0BF0587445FFD48724C7D591A8D4B602CFFDD5642ADFB3952A3003244415E59`


### Final source checkpoints

- `backend/app/services/ai_learner_analysis_service.py`
  - SHA256: `89D61C7DE187DEA836276DE2804CC96F356C6330875527084EA8BC48FCE76E4F`
- `backend/app/services/ai_study_plan_service.py`
  - SHA256: `EFD62F5A9273E441D9BF32AF2028C73E6051378CD20CE8651693DC6481D0A8CB`
- `backend/app/services/targeted_revision_service.py`
  - SHA256: `2A507925E4D0D64763116DD101D2D3A32CB53F3DBF401ABBB5F212C93C21E8DD`
- `backend/app/schemas/targeted_revision_attempt.py`
  - SHA256: `3D8387294DC046434D75423EC76D13FB8452F19E711EC6FFAC4B3E966B9B9294`
- `backend/app/routers/targeted_revision.py`
  - SHA256: `931CC51CD873CA493410F8D2C0A968EC8F12A20C97760C68BA1354C99B49F4E0`
- `backend/app/models/targeted_revision_attempt.py`
  - SHA256: `6FE612F1E31C97C80A93933F30F4DCCBBFD4A1C0B457BA6962C51E53C1D7C074`
- `backend/app/models/targeted_revision_answer.py`
  - SHA256: `4D9F94256BC5E89B818FCB06C467577EEF665A84D06F0453AA00ACEB81534911`
- `backend/app/services/topic_mastery_service.py`
  - SHA256: `4619667E00A91EFD9EAD457243AE1F4D226253A22F15B12EC2A8BFDAD2CAC908`
- `backend/app/services/ai_progress_service.py`
  - SHA256: `2A68900CC2B3F27010869E754D356D49F3B6071486D05368A297D66069B77969`
- `backend/app/services/exam_service.py`
  - SHA256: `45D53467A01AC119BAA470170A592EA7E56E5D8AABD2E81176A11C82A7E70821`
- `backend/app/services/ai_recommendation_context_service.py`
  - SHA256: `25668472D5B8FD3E99C148DA59303DF70F849149AE69A585C03067B92EF3A7A9`
- `backend/app/schemas/learner_profile.py`
  - SHA256: `0BA63499C67443C372BAF4BC63C2CE87C55289FF24E8E50C2BBF6EDF81409497`
- `ai_engine/recommendation/plan_adapter.py`
  - SHA256: `0B50C8DCE939C1B8C64512D8AD13040F333A39AB29DBB6B15930C47EBAE0DD75`
- `ai_engine/recommendation/study_planner.py`
  - SHA256: `069CEDD2A83FC8B460340124E780375224B478EFF367B96FE0FBCE1E44B18BB0`
- `ai_engine/recommendation/adaptive_learning.py`
  - SHA256: `B6DA2D80ED9E18A02EC035976A011C762843F4C95C772865FE6FDAC701D86933`
- `assessment/scoring/targeted_revision.py`
  - SHA256: `FD9AC0EDCEA9E2829DF8E4D453CFB477531074B4B248134CDEEFA70864E9FD14`
- `assessment/question_management/loader.py`
  - SHA256: `6CDFAB208704B7B477C4ECCB3D7E4E4384D9810EC2C59AF9907BCAC737D1B6BA`


### Verified isolated database checkpoint

- Database: learnova_integration_test
- Alembic revision: d7a2f9c4b610
- Public tables: 22
- Indexes: 70
- Constraints: 194
- Historical revision attempts: 2
- Historical revision answers: 0
- Recommendation baseline: 64 rows

The A10.7 audit operation verifies archived database evidence
without establishing a new database connection.

The original configured database, neondb, remains outside
the A10 correction and regression scope.

Baseline artifact: `LEARNOVA_A9_10_5D_VERIFIED_BASELINE_20261205_225203_349841.json`

Baseline SHA256: `47AAEFECC8C52450CBE6FDCD0D2F89D5FAFFFE5BEC399591D9014465699F0D17`

Concurrency recovery artifact: `LEARNOVA_A10_6B_RECOVERY_20261206_155501_883546.json`

Recovery SHA256: `955B2E7338DE52D134D602ECA1D7B8186A8C257D96AEE7FEA91C009CD4B1AB56`



### Remaining scope and limitations

The following remain open or outside A10 acceptance:

1. Complete integration assessment of the remaining original
   AI modules and unresolved academic mastery policy.
2. Frontend targeted revision submission and feedback integration.
3. Persistent post-submission review endpoint, if required.
4. Historical incomplete revision snapshot migration policy.
5. Production/original database reconciliation and migration.
6. Broader end-to-end and deployment verification.
7. Concurrent enrollment/profile modification behavior beyond
   the tested transaction scenarios.
8. Educational calibration of revision planning weights.
9. Performance/scalability of reading all submitted revision
   evidence for a learner and course.
10. Live provider and clean deployment verification outside
    the already documented tested scopes.

No claim is made that every original AI module is integrated or
that the complete Learnova application is production-ready.

Next stage: A11 - Remaining original AI module integration
and unresolved policy review.



---

<!-- LEARNOVA_A11_FINAL_CHECKPOINT_V1 -->

## A11 - Original AI integration checkpoint

Checkpoint date: 2026-12-07.

Status: A11.1-A11.8 accepted within their documented tested scopes. A11.9B records the permanent audit update; final independent audit verification remains A11.9C.

This checkpoint supersedes earlier A11 pending descriptions without erasing historical findings, test observations or previously recorded limitations.

The original database has not been activated under the new policy. Full production readiness and end-to-end integration are not established.

### A11 implementation and acceptance summary

| Phase | Verified integration scope |
|---|---|
| A11.1 | Original diagnostic workflow and report integrated with backend persistence. Existing diagnostic ownership and assessment lifecycle retained. |
| A11.2 | Original ordinary quiz scorer integrated. Complete assigned-answer validation, atomic quiz/mastery persistence and concurrency protection verified. |
| A11.3 | Separate adaptive AI practice implemented with original generation and scoring, immutable assignments, ownership protection and independent persisted attempts. |
| A11.4 | Original learner profile validator adopted. Valid creation and partial update contracts preserved; selected-course and study-duration inputs reach planning. |
| A11.5 | Original question-bank validator connected to runtime loading and importer validation. Twelve courses, 192 topics and 1152 questions verified; malformed generation inputs rejected. |
| A11.6 | Original wrong-answer explainer connected to authenticated submitted adaptive practice. Trusted assignment evidence, provider fallback and rejection boundaries verified. |
| A11.7 | Original weighted mastery policy reconciled with existing diagnostic blending. Three historical scores changed in isolated database; 47 preserved. |
| A11.8 | All original module connectivity reconciled. Actual authenticated downstream analysis, progress, planning, revision and examination behavior verified. |

### Current architecture and policy

- Ordinary quiz submissions use the original scorer with full assigned-question validation.
- Academic quiz mastery uses the original weighted recent-evidence strategy.
- One quiz uses its score; two use weights 0.4 and 0.6; three recent quizzes use 0.2, 0.3 and 0.5.
- The highest valid diagnostic score remains the diagnostic component.
- When both quiz and diagnostic evidence exist, the combined academic score uses a 50:50 blend.
- Missing quiz evidence is distinct from a zero quiz score.
- Academic mastery determines progress completion and examination eligibility at the 80 percent threshold.
- Targeted revision supplies separate planning evidence without rewriting academic mastery.
- Adaptive practice has independent attempt persistence and does not write academic mastery.
- Examination evidence influences planning without replacing ordinary academic mastery.
- Study-plan generation uses the original initial and adaptive planners.
- Legacy rule recommendation generation is retired; active recommendations are AI-generated.
- Conversational AI tutor and original wrong-answer explainer retain separate responsibilities.

### Accepted isolated mastery activation

- Historical mastery records verified: 50.
- Historical scores changed: 3.
- Historical scores preserved: 47.
- Historical threshold classifications changed: 0.
- Activated application source files: 3.
- Original weighted algorithm preserved byte-for-byte.
- Original database activation: NOT_AUTHORIZED.

### Original AI connectivity acceptance

| Metric | Verified result |
|---|---:|
| authenticated mastery transitions | 5 |
| database table fingerprints restored | 23 |
| direct original callable sites | 25 |
| direct static modules | 17 |
| disconnected module candidates | 0 |
| dynamic reference observations | 444 |
| explicit original binding identity checks | 8 |
| focused authenticated route contracts | 12 |
| function name overlaps reconciled | 3 |
| openapi paths | 58 |
| original modules | 33 |
| package initializers | 6 |
| planner scenarios | 7 |
| protected repository files | 429 |
| python source modules | 131 |
| reflective calls reviewed | 6 |
| revision feedback scenarios | 1 |
| stage exam questions | 30 |
| static import candidates resolved | 32 |
| transitive static modules | 10 |
| unsafe operations | 0 |

Static reachability and callable identity verification do not prove every runtime branch.

### Authenticated downstream behavior

| Academic mastery | Planning mastery | Progress completed | Examination unlocked |
|---:|---:|---|---|
| 0% | 0.0% | False | False |
| 60% | 60.0% | False | False |
| 80% | 80.0% | True | True |
| 100% | 100.0% | True | True |
| 50% | 50.0% | False | False |

The authenticated fixture verified mastery transitions 0, 60, 80, 100 and 50 percent.
Nine other prerequisite mastery records were prepared as controlled rollback fixtures.

| Planner mastery input | Daily minutes | Generated recommendations | Adaptive |
|---:|---:|---:|---|
| 0 | 60 | 3 | False |
| 60 | 60 | 3 | True |
| 100 | 60 | 3 | True |
| 50 | 60 | 3 | True |
| 50 | 90 | 4 | True |
| 75 | 90 | 5 | True |
| 75 | 90 | 5 | True |

A successful targeted revision changed planning mastery from 50 to 75 percent while academic mastery remained 50 percent.
An already assigned 30-question Stage 1 examination was submitted successfully with a 100 percent score. Its history and progress were updated without overwriting academic mastery.
A11.8 did not independently establish the effect of low examination scores on the planning cap.

### Current finding disposition register

This register is a scoped reconciliation of existing findings, not a declaration that all 64 issues are fully resolved.
Earlier corrections are retained from their documented checkpoints. Historical report status and integrity alone do not establish new functional acceptance.

| Finding | Disposition | Current evidence and residual scope | Checkpoint |
|---|---|---|---|
| AUD-001 | RECONCILED_ISOLATED | Original weighted quiz mastery adopted with existing highest-diagnostic 50:50 blend. Historical recalculation restricted to isolated database. | A11.7 and A11.8 |
| AUD-002 | BACKEND_PROTECTED_RESIDUAL | Backend complete-assignment scoring protection retained. Historical original-database examination inconsistency and standalone partial-answer behavior are not universally closed. | A7.9, A9.10, A11.2 |
| AUD-003 | PRIOR_CORRECTION_RETAINED | Python-specific curriculum fallback corrected within documented curriculum scope. | A9.7 |
| AUD-004 | PRIOR_CORRECTION_RETAINED | Working-directory-independent curriculum paths verified. | A9.7 |
| AUD-005 | PRIOR_CORRECTION_RETAINED | Backend adapter requires valid positive learner identity; unsafe fallback removed. Standalone symbolic learner identifiers remain supported separately. | A9.8 |
| AUD-006 | CORRECTED_WITH_LIMITATIONS | Course-neutral explanation and provider configuration corrections retained. Authenticated wrong-answer explanation integrated. Fallback is intentional; live explanation accuracy and explicit fallback provenance remain unverified. | A9.9, A11.6 |
| AUD-007 | VERIFIED_A11_SCOPE | Original profile validator adopted by backend. Supported daily study duration and planner propagation verified. Creation and partial update contracts remain distinct. | A9.8, A11.4, A11.8 |
| AUD-008 | VERIFIED_WITH_LIMITATIONS | Chronological ordinary quiz evidence and weighted calculations verified in documented scenarios. Universal historical regrading and every standalone ordering assumption are not established. | A7.7, A11.2, A11.7 |
| AUD-009 | VERIFIED_A11_SCOPE | Academic mastery completion threshold of 80 percent verified through improvement and decline. | A11.7, A11.8 |
| AUD-010 | RECONCILED_ISOLATED | Original weighted mastery calculator now contributes to authoritative persisted academic mastery. Stored combined diagnostic and quiz mastery remains intentional downstream input. | A11.7, A11.8 |
| AUD-011 | VERIFIED_A11_SCOPE | Progress and learner analysis agree on authenticated weighted mastery transitions. Planning-only revision evidence remains separate. | A11.7, A11.8 |
| AUD-012 | VERIFIED_A11_SCOPE | Original diagnostic workflow and reporting integrated through backend persistence wrapper. | A11.1 |
| AUD-013 | VERIFIED_A11_SCOPE | Original ordinary quiz scorer connected with complete-assignment validation and atomic persistence. | A11.2 |
| AUD-014 | VERIFIED_A11_SCOPE | Original quiz generation connected through separate adaptive practice workflow. Ordinary database quizzes remain a distinct assessment mode. | A11.3 |
| AUD-015 | VERIFIED_A11_SCOPE | Original profile validation directly adopted by backend creation and update flows within tested contracts. | A11.4 |
| AUD-016 | VERIFIED_A11_SCOPE | Original explainer connected to authenticated submitted adaptive-practice wrong answers. Conversational tutor intentionally remains separate. | A11.6 |
| AUD-017 | CLOSED_IN_TESTED_SCOPE | Original question validation invoked through public question-bank loader and importer validation boundary. Malformed runtime generation rejected; formal AUD-017 acceptance retained. | A11.5 |
| AUD-018 | ISOLATED_PROTECTION_VERIFIED | Quiz and mastery transaction atomicity and shared learner locking verified. Production database constraints still require authorized deployment. | A9.10, A11.2 |
| AUD-019 | PRIOR_CORRECTION_RETAINED | Targeted revision submission and planning feedback implemented. Frontend integration remains pending. | A10, A11.8 |
| AUD-020 | ARCHITECTURE_RECONCILED | Legacy rule generation retired. AI-only recommendation generation retained with lifecycle protection. | A9.5, A9.10, A11.8 |
| AUD-021 | PRIOR_CORRECTION_RETAINED | Invalid Data Science prerequisite reference corrected. | A9.7 |
| AUD-022 | PRIOR_CORRECTION_RETAINED | OOP syllabus category inconsistency corrected. | A9.7 |
| AUD-023 | PRIOR_CORRECTION_RETAINED | OOP prerequisite metadata alignment corrected. | A9.7 |
| AUD-024 | PRIOR_CORRECTION_RETAINED | Duplicate identifier and malformed prerequisite graph rejection verified within original validator scope. | A9.7, A11.5 |
| AUD-025 | PRIOR_CORRECTION_RETAINED | CSV and JSON prerequisite metadata differences aligned. | A9.7 |
| AUD-026 | DEFERRED_CONTENT_ENHANCEMENT | Historical personalization metadata coverage limitation retained. A11 does not populate missing curriculum metadata. | A9.7 |
| AUD-027 | DEFERRED_CONTENT_ENHANCEMENT | Historical default study-duration quality limitation retained. Educational calibration not completed. | A9.7 |
| AUD-028 | PRIOR_CORRECTION_RETAINED | Existing curriculum synchronization, preserved identifiers and repeated-import behavior verified. Broader importer concurrency and historical reconciliation remain outside scope. | A9.7 |
| AUD-029 | CORRECTED_WITH_LIMITATIONS | Original validation gate and runtime question validation connected. Deliberately mismatched registry/importer source-path configuration remains a residual concern. | A9.7, A11.5 |
| AUD-030 | PRIOR_CORRECTION_RETAINED | Prerequisite validation connected to curriculum importer. | A9.7 |
| AUD-031 | DEFERRED_CONTENT_ENHANCEMENT | Learning material coverage remains concentrated in Python. Additional course content and external URL verification remain pending. | A9.7 |
| AUD-032 | PRIOR_CORRECTION_RETAINED | Assessment working-directory correction retained within documented scope. Other maintenance script portability is not universally established. | A9.7 |
| AUD-033 | PARTIAL_REMAINING | Argon2 dependency declaration correction retained. Full direct dependency audit and clean-environment installation remain pending. | A9.8 |
| AUD-034 | DEFERRED_MAINTENANCE | Legacy hardcoded course identifier maintenance risk remains. Maintenance scripts were not executed or rewritten. | A9.8 |
| AUD-035 | PRIOR_CORRECTION_RETAINED | Minimum study allocation correction verified within documented planner constraints. | A9.6 |
| AUD-036 | PRIOR_CORRECTION_RETAINED | Unsafe study-duration conversion rejected within tested adapter scope. | A9.6 |
| AUD-037 | PRIOR_CORRECTION_RETAINED | Cross-learner adaptive comparison protection retained. | A9.6 |
| AUD-038 | PRIOR_CORRECTION_RETAINED | Cross-course adaptive comparison protection retained. | A9.6 |
| AUD-039 | PRIOR_CORRECTION_RETAINED | Allocation-only adaptive change reporting corrected. | A9.6 |
| AUD-040 | PRIOR_CORRECTION_RETAINED | Explicit null protection retained for required profile fields. Full frontend input contract remains to be checked. | A9.8, A11.4 |
| AUD-041 | PRIOR_CORRECTION_RETAINED | Boolean and invalid profile course identifiers rejected in documented scope. | A9.8, A11.4 |
| AUD-042 | ISOLATED_PROTECTION_VERIFIED | Quiz transaction rollback and mastery write protection verified. Every possible database connection-loss and post-commit response failure is not established. | A9.10, A11.2 |
| AUD-043 | PRIOR_CORRECTION_RETAINED | Invalid direct-service quiz answer options rejected. | A9.8, A11.2 |
| AUD-044 | CORRECTED_WITH_LIMITATIONS | Adapter and weighted evidence validation strengthened. Arbitrarily malformed persisted evidence and every direct service entry point are not universally certified. | A9.8, A11.7 |
| AUD-045 | ORIGINAL_DATABASE_PENDING | Isolated historical repair and weighted-policy recalculation completed within their respective evidence scopes. Original historical mastery reconciliation remains unauthorized. | A9.10, A11.7 |
| AUD-046 | ISOLATED_PROTECTION_VERIFIED | Composite learner-topic mastery uniqueness installed and tested in isolated database. | A9.10 |
| AUD-047 | VERIFIED_A11_SCOPE | Progress completion and examination eligibility use consistent academic mastery threshold in authenticated transition scenarios. | A11.7, A11.8 |
| AUD-048 | BACKEND_PROTECTED_RESIDUAL | Backend examination history is learner/course scoped. Universal standalone foreign-history validation closure is not established by A11.8. | A7.9, A11.8 |
| AUD-049 | POLICY_REVIEW_PENDING | Count-based unlock and syllabus-prefix examination question selection remain a separate policy concern. A11.8 verifies threshold crossing, not arbitrary non-prefix completion semantics. | A7.9, A11.8 |
| AUD-050 | ISOLATED_PROTECTION_VERIFIED | Examination attempt numbering uniqueness and concurrent submission protection verified in isolated testing. | A9.10 |
| AUD-051 | ORIGINAL_DATABASE_PENDING | Current examination validator and isolated historical records have documented verification. Original incorrect historical examination records still require authorized reconciliation. | A9.10 |
| AUD-052 | ARCHITECTURE_RECONCILED | Stale legacy quiz recommendation correction retained; original rule generator subsequently retired. | A9.5 |
| AUD-053 | ARCHITECTURE_RECONCILED | Material completion separated from AI recommendation completion. Explicit lifecycle transitions retained. | A9.5, A9.11 |
| AUD-054 | VERIFIED_WITH_LIMITATIONS | Examination-context integrity validation has been implemented and exercised in prior correction scopes. A11.8 verifies valid exam evidence propagation; low-score planning cap is not independently established by that run. | A9, A11.8 |
| AUD-055 | ARCHITECTURE_RECONCILED | Legacy rule generation retired. AI planning restricted to selected enrolled course in documented tests. | A9.5, A9.11 |
| AUD-056 | ISOLATED_PROTECTION_VERIFIED | Canonical active AI recommendation reuse and uniqueness protections verified in isolated sequential and concurrency testing. | A9.10, A11.8 |
| AUD-057 | PRIOR_CORRECTION_RETAINED | Superseded recommendation reactivation blocked. Existing lifecycle transition protection retained. | A9.5, A9.10 |
| AUD-058 | PRIOR_CORRECTION_RETAINED | Malformed historical analysis snapshot rejection and recovery verified. | A9.6 |
| AUD-059 | CORRECTED_WITH_LIMITATIONS | Immutable revision snapshots implemented for new assignments. Legacy incomplete snapshots preserved and rejected; historical backfill remains pending. | A10 |
| AUD-060 | ISOLATED_PROTECTION_VERIFIED | Unique attempt-question revision answer constraint installed and verified through actual isolated database rejection. | A9.10, A10 |
| AUD-061 | PRIOR_CORRECTION_RETAINED | Duplicate assigned revision question identifiers rejected. | A10 |
| AUD-062 | OFFLINE_PROVIDER_VERIFIED | Unsafe non-STOP provider responses rejected within mocked provider and authenticated HTTP scopes. Current live provider compatibility remains outside A11. | A9.9, A11.6 |
| AUD-063 | OFFLINE_PROVIDER_VERIFIED | Malformed provider responses converted to controlled failures or fallback in documented scopes. | A9.9, A11.6 |
| AUD-064 | ORIGINAL_DATABASE_PENDING | Isolated migration chain advanced to a113b2a9e701. Original database migration and deployment remain unauthorized. | A9.10, A11.3, A11.7 |

### Disposition accounting

| Disposition | Findings |
|---|---:|
| ARCHITECTURE_RECONCILED | 4 |
| BACKEND_PROTECTED_RESIDUAL | 2 |
| CLOSED_IN_TESTED_SCOPE | 1 |
| CORRECTED_WITH_LIMITATIONS | 4 |
| DEFERRED_CONTENT_ENHANCEMENT | 3 |
| DEFERRED_MAINTENANCE | 1 |
| ISOLATED_PROTECTION_VERIFIED | 6 |
| OFFLINE_PROVIDER_VERIFIED | 2 |
| ORIGINAL_DATABASE_PENDING | 3 |
| PARTIAL_REMAINING | 1 |
| POLICY_REVIEW_PENDING | 1 |
| PRIOR_CORRECTION_RETAINED | 23 |
| RECONCILED_ISOLATED | 2 |
| VERIFIED_A11_SCOPE | 9 |
| VERIFIED_WITH_LIMITATIONS | 2 |
| Total | 64 |

### Verification accounting

- Accepted cumulative verification ledger before A11.9B: 220463 checks.
- A11.8B accepted checks: 471.
- A11.8E-R/A11.9A-R accepted checks: 294.
- The interrupted 289-check transition was not counted again.
- Historical audit totals use different accounting scopes and must not be directly summed with the current mixed-check ledger.
- Counts include repeated assertions, source integrity checks and runtime observations; they are not independent feature or test-case counts.
- A11.9B is documentation verification, not additional application runtime coverage.

### Accepted evidence index

#### A11.1
- `LEARNOVA_A11_1C_DIAGNOSTIC_REGRESSION_20261206_193136_040102.txt`
  SHA256: `98ABA5E866403B22F5314E28A159061D9D4F4F1F4D643C4639E11D398994BF1A`

#### A11.2
- `LEARNOVA_A11_2C_R_QUIZ_REGRESSION_20261206_195302_748969.txt`
  SHA256: `69525C4CC0E90B0948C18F713F019950A6EDD7E9CF4C416FAE441CF065AB84E4`
- `LEARNOVA_A11_2D_QUIZ_CONCURRENCY_20261206_200128_829365.txt`
  SHA256: `3B2E5E9FDEBDD7D3DCEC1040A799FAC6BCB118129879E6AF86F65493E9349D57`

#### A11.3
- `LEARNOVA_A11_3B2C_R_MIGRATION_20261206_213311_028143.txt`
  SHA256: `AAFC4C695C958E2D823F3A596C75C38F9BA8E759B8FE12844DD9C47B7458E6F5`
- `LEARNOVA_A11_3C1_PRACTICE_REGRESSION_20261206_213748_121358.txt`
  SHA256: `7BF5F79C384E04C8F4EBD04912819505E5F51295685D2792A09C794A9E45B5FE`
- `LEARNOVA_A11_3C2_CONCURRENCY_20261206_220006_150033.txt`
  SHA256: `AF0C604CF1BD85C7874F7D1246C14ABAD06C2036082B85457F9FB5302EBBABBB`

#### A11.4
- `LEARNOVA_A11_4C2_PROFILE_REGRESSION_20261206_222249_008469.txt`
  SHA256: `ABBD5B7FD8E74D1C93669E4CAB52A28D7A16C95E95E1BA4D63514B45B30A5E73`

#### A11.5
- `LEARNOVA_A11_5B3_RUNTIME_CORRECTION_20261207_155236_678991.txt`
  SHA256: `94ED3E4C283A66E2754F97A2DA0C88FF7DF70B49029BF8B5326A31EDE32DDA14`
- `LEARNOVA_A11_5B4_B_R2_AUTHENTICATED_20261207_160452_720219.txt`
  SHA256: `C5383D84F0AC3FFFB23D3B3C26085D72D6FEDE1767479AA647EB713020B1D9F8`
- `LEARNOVA_A11_5B5_A11_6A_TRANSITION_20261207_160922_260690.txt`
  SHA256: `436F2EF78506F3EAEF0387DE5EC5652B0C45C8A702468733CD4D7CA68F9915FE`

#### A11.6
- `LEARNOVA_A11_6D_AUTHENTICATED_EXPLAINER_20261207_162210_588425.txt`
  SHA256: `0C8EDCC77FBD67C122A66E2C3973EA986AEB879271DFAF1E9FD34381FAB1884F`
- `LEARNOVA_A11_6E_A11_7A_TRANSITION_20261207_162843_855743.txt`
  SHA256: `6FABAB6B91F93953A8E0927463C636B8259CD6D0122A5363D7D22B9ED7FB28D6`

#### A11.7
- `LEARNOVA_A11_7D_ACTIVATION_20261207_172841_246562.txt`
  SHA256: `C072CD78204C810945BA8B5186A342686F591B2FE5B0180D5C6E2D751120B2A6`
- `LEARNOVA_A11_7E_R_AUTHENTICATED_RECOVERY_20261207_174255_812489.txt`
  SHA256: `FAD44BB2D0486E5F8C5D0095EFD2D1388E4F41ED63084FF6B4AAC0662F5EEE5E`
- `LEARNOVA_A11_7F_A11_8A_TRANSITION_20261207_174825_673208.txt`
  SHA256: `4AA7BCB8D755A1E1413BF5A70194F8298A28ACD3821B7049C043F5CFE228BD09`

#### A11.8
- `LEARNOVA_A11_8B_CONNECTIVITY_REGRESSION_20261207_175531_052774.txt`
  SHA256: `3419A7E383D6180E4B0610A9B848C0CC88B31645621F188D14DFD5D1C02C050C`

#### Formal acceptance records

- `LEARNOVA_A11_6_EXPLAINER_ACCEPTANCE_20261207_162843_855743.json`
  SHA256: `75E63A62A8F4B4B31BC9BC15BCDBEF58AA7E5329A65A40233DB2AB856F22906D`
- `LEARNOVA_A11_7_MASTERY_ACCEPTANCE_20261207_174825_673208.json`
  SHA256: `EA6EF335CDAA850A001710A8C945756F023090C955796AF9F75CDFCCBEB246C7`
- `LEARNOVA_AUD_017_ACCEPTANCE_20261207_160922_260690.json`
  SHA256: `0927F3B47142270FCD2A6887F4D5A6E8FDFC61CB0B6D01277794E5A5CB391233`
- `LEARNOVA_A11_8_CONNECTIVITY_ACCEPTANCE_20261207_180945_614064.json`
  SHA256: `52494DF18B6DD63D44D0F0E0874EF6976A0C289D8A985B80A5C6B8AEB5FBAFCC`
- `LEARNOVA_A11_8E_R_A11_9A_R_TRANSITION_20261207_180945_614064.txt`
  SHA256: `AAB20ACEB37D33C5AAD4E5F40E27C165D5A8E66F379A32B5D32F5D63023E4671`

### Historical execution inventory

Historical report status is recorded as observed. Interrupted executions are retained as evidence and are not automatically counted as accepted tests.

| Report | Recorded status | SHA256 |
|---|---|---|
| `LEARNOVA_A11_1A_DIAGNOSTIC_SOURCE_20261206_191717_933402.txt` | SUCCESS | `E0813820D486CE46C7DE2F9E76683E8405C8AE5BB605531DECE7CEA5B0A04B76` |
| `LEARNOVA_A11_1B_DIAGNOSTIC_IMPLEMENTATION_20261206_192658_664655.txt` | SUCCESS | `F961D14373C9782399FFD0CA5255C2382EAD1BC854E4230C41847D1E8961C613` |
| `LEARNOVA_A11_1C_DIAGNOSTIC_REGRESSION_20261206_193136_040102.txt` | SUCCESS | `98ABA5E866403B22F5314E28A159061D9D4F4F1F4D643C4639E11D398994BF1A` |
| `LEARNOVA_A11_2A_R_QUIZ_SCORING_SOURCE_20261206_193641_019180.txt` | SUCCESS | `A39351DDED3227F416449148623DCBA26C5BE879C1F6881A7E0E7D09A229FDB0` |
| `LEARNOVA_A11_2B_QUIZ_SCORING_IMPLEMENTATION_20261206_194043_156170.txt` | SUCCESS | `F20B652AD5B09015D3E6C17D7D4EF91A35FA9912312EC50FBE5935093D3E6A78` |
| `LEARNOVA_A11_2C_QUIZ_SCORING_REGRESSION_20261206_194514_061652.txt` | INTERRUPTED | `20F8DBF50D6FEF5F04E3DF00E4EA9E4EA027DFF0F0DDC9CB157663F7CC493462` |
| `LEARNOVA_A11_2C_R_QUIZ_REGRESSION_20261206_195302_748969.txt` | SUCCESS | `69525C4CC0E90B0948C18F713F019950A6EDD7E9CF4C416FAE441CF065AB84E4` |
| `LEARNOVA_A11_2D_QUIZ_CONCURRENCY_20261206_200128_829365.txt` | SUCCESS | `3B2E5E9FDEBDD7D3DCEC1040A799FAC6BCB118129879E6AF86F65493E9349D57` |
| `LEARNOVA_A11_3A_QUIZ_GENERATION_SOURCE_20261206_200435_672400.txt` | SUCCESS | `5D364D4D3D6C8B013A15BAC6D6FB93A39D796020CAAC32C82422F77F424E78F4` |
| `LEARNOVA_A11_3B1_D_GENERATOR_DIAGNOSIS_20261206_202146_489295.txt` | DIAGNOSIS COMPLETE | `A7713F87AAC0BAE454215F8EA64DD3E80EA7EBB6AF42E3A674F08E52D76277FE` |
| `LEARNOVA_A11_3B1_R_PRACTICE_ENGINE_20261206_203331_507940.txt` | SUCCESS | `7BDDAB51C4FE3870C0B2B3753F453D06640D422AF2E15D6DE4F0B53E985F1AF6` |
| `LEARNOVA_A11_3B2A_PRACTICE_API_20261206_203719_758174.txt` | SUCCESS | `0EEFCFA9C531EEC6651C5356645B6DAAD47115B7F0F1C846876E3DAD06973894` |
| `LEARNOVA_A11_3B2B_INSTALLATION_20261206_212233_440952.txt` | INTERRUPTED | `C3F343AA0D05E5D1AECC3054D57A0F08E132B8E950A70738CD4FC807A6D8E571` |
| `LEARNOVA_A11_3B2B_R_INSTALLATION_20261206_212608_673584.txt` | SUCCESS | `A99E8E40786DB7467AA04EB621EB954DEAC5986A9C4262BD119B7E8755B51153` |
| `LEARNOVA_A11_3B2C_PRACTICE_MIGRATION_20261206_212959_934360.txt` | INTERRUPTED | `EF6A4C140AD498FDCEA5F8D41B6F39F93E4A3B9D08B8640F043EE2D42FDB368D` |
| `LEARNOVA_A11_3B2C_R_MIGRATION_20261206_213311_028143.txt` | SUCCESS | `AAFC4C695C958E2D823F3A596C75C38F9BA8E759B8FE12844DD9C47B7458E6F5` |
| `LEARNOVA_A11_3C1_PRACTICE_REGRESSION_20261206_213748_121358.txt` | SUCCESS | `7BF5F79C384E04C8F4EBD04912819505E5F51295685D2792A09C794A9E45B5FE` |
| `LEARNOVA_A11_3C2_CONCURRENCY_20261206_220006_150033.txt` | SUCCESS | `AF0C604CF1BD85C7874F7D1246C14ABAD06C2036082B85457F9FB5302EBBABBB` |
| `LEARNOVA_A11_4A_PROFILE_SOURCE_20261206_220257_192637.txt` | SUCCESS | `1023F49F22B97116064536BE9DD65355B00EDD2B5F69DAE73FE935E065513ECD` |
| `LEARNOVA_A11_4B_PROFILE_IMPLEMENTATION_20261206_221530_338165.txt` | SUCCESS | `A88DB2FC34923AD763382ADDB7827E37BA2FB159C942967B9F61CC56EA686293` |
| `LEARNOVA_A11_4C1_ONBOARDING_DIAGNOSIS_20261206_222053_818351.txt` | DIAGNOSIS COMPLETE | `24EF2927570EF00AFE0AABAD48EC3962B090A191BF385F2E6363E50AE0712C53` |
| `LEARNOVA_A11_4C2_PROFILE_REGRESSION_20261206_222249_008469.txt` | SUCCESS | `ABBD5B7FD8E74D1C93669E4CAB52A28D7A16C95E95E1BA4D63514B45B30A5E73` |
| `LEARNOVA_A11_4C_PROFILE_REGRESSION_20261206_221739_668049.txt` | INTERRUPTED | `13947FDCF45E16A7D4CC4027FCF828DE8EECC078FE2E45CDED11DC4200DE64FE` |
| `LEARNOVA_A11_5A_R2_IMPORTER_RECOVERY_20261207_154225_581192.txt` | SUCCESS | `9AF04C54217940923009C6277AAE0837A677768399E5A95AEC0CF017322B4814` |
| `LEARNOVA_A11_5A_R_VALIDATOR_INTEGRATION_20261207_152752_847027.txt` | INTERRUPTED | `41D116261862EBC8CD6076BB3EEE6718CD2BE11A2D468681652A8CD710FD6F30` |
| `LEARNOVA_A11_5A_VALIDATOR_INTEGRATION_20261207_152609_643508.txt` | INTERRUPTED | `D9F42131CC1E137D343C5CA62316074CF5BE5C5C5EF05CE8D863C3F5C8C18F6C` |
| `LEARNOVA_A11_5B1_RUNTIME_BOUNDARY_20261207_154546_952739.txt` | SUCCESS | `05F07A33DB5522E4DA27A762BE1C9DC3C60714B8EF21A93252BA2F0AD9404E74` |
| `LEARNOVA_A11_5B2_MALFORMED_RUNTIME_20261207_155022_139148.txt` | SUCCESS | `B6CACE382A51242F548A4C8B3D59F9BAC8B13F4BD8A8AF01DF47FC1197EDABE5` |
| `LEARNOVA_A11_5B3_RUNTIME_CORRECTION_20261207_155236_678991.txt` | SUCCESS | `94ED3E4C283A66E2754F97A2DA0C88FF7DF70B49029BF8B5326A31EDE32DDA14` |
| `LEARNOVA_A11_5B4_A_INTEGRATION_20261207_155453_067748.txt` | SUCCESS | `F48AB4B72FE4F85B3796DDB172180ABD28FBB154B13C9D853BDA5E0B60DBF2DA` |
| `LEARNOVA_A11_5B4_B_API_REGRESSION_20261207_160007_839688.txt` | INTERRUPTED | `45D2F2DD592070A767468DBC9BA47B2DEF629D8AAF2132D917CC755A0A5C2CEF` |
| `LEARNOVA_A11_5B4_B_R1_API_CONTRACTS_20261207_160129_292799.txt` | INTERRUPTED | `6557B5A3345484D3DDFBED7521F2EFB6660E65EE85384A7F3A19F4D791E21A4D` |
| `LEARNOVA_A11_5B4_B_R2_AUTHENTICATED_20261207_160452_720219.txt` | SUCCESS | `C5383D84F0AC3FFFB23D3B3C26085D72D6FEDE1767479AA647EB713020B1D9F8` |
| `LEARNOVA_A11_5B5_A11_6A_TRANSITION_20261207_160922_260690.txt` | SUCCESS | `436F2EF78506F3EAEF0387DE5EC5652B0C45C8A702468733CD4D7CA68F9915FE` |
| `LEARNOVA_A11_6B_EXPLAINER_BOUNDARY_20261207_161358_633114.txt` | SUCCESS | `1E24916CEC06F5F574C6746001DB6B6935754FD1C87E7AB76E29BB6A85D200B8` |
| `LEARNOVA_A11_6C_EXPLAINER_INTEGRATION_20261207_161801_316771.txt` | SUCCESS | `15425BF3F327A16CE0D08AA6BE56A4AE38193E707EEA8EDEB95FB5AAC06A908A` |
| `LEARNOVA_A11_6D_AUTHENTICATED_EXPLAINER_20261207_162210_588425.txt` | SUCCESS | `0C8EDCC77FBD67C122A66E2C3973EA986AEB879271DFAF1E9FD34381FAB1884F` |
| `LEARNOVA_A11_6E_A11_7A_TRANSITION_20261207_162843_855743.txt` | SUCCESS | `6FABAB6B91F93953A8E0927463C636B8259CD6D0122A5363D7D22B9ED7FB28D6` |
| `LEARNOVA_A11_7B_MASTERY_DIFFERENTIAL_20261207_163412_023523.txt` | SUCCESS | `3272C5E30F633F1A85BF759155C0D8E416045B89DBC4FDA63ABBF9558986CB85` |
| `LEARNOVA_A11_7C_D_MASTERY_PREPARATION_20261207_163932_698878.txt` | SUCCESS | `FA9E29F93BC9B58E7C3D8E80097AF9B3001DBB689F9F7F791F504A97E276863D` |
| `LEARNOVA_A11_7D_ACTIVATION_20261207_172841_246562.txt` | SUCCESS | `C072CD78204C810945BA8B5186A342686F591B2FE5B0180D5C6E2D751120B2A6` |
| `LEARNOVA_A11_7D_RUNTIME_20261207_164426_572757.txt` | INTERRUPTED | `BCCAEB184AD1E0C750C89CB551ACBD8E0D630426777C893FCA3B94E1B1C40A7A` |
| `LEARNOVA_A11_7D_RUNTIME_R_20261207_164837_659596.txt` | SUCCESS | `926892221C47C0A8ECB7F04DF934B205A85A120928082F5CEB86FE059F027BDC` |
| `LEARNOVA_A11_7E_AUTHENTICATED_MASTERY_20261207_173508_996723.txt` | INTERRUPTED | `DFA3F09482CFF73A85910A8DDAA8F524C566A1BD66D6A27394376180B95D161F` |
| `LEARNOVA_A11_7E_R_AUTHENTICATED_RECOVERY_20261207_174255_812489.txt` | SUCCESS | `FAD44BB2D0486E5F8C5D0095EFD2D1388E4F41ED63084FF6B4AAC0662F5EEE5E` |
| `LEARNOVA_A11_7E_R_CONTRACT_20261207_173739_943953.txt` | SUCCESS | `C991BE54A4640E9F349176BE4B7027FF1215E5D02076BE72884B9A14BCFA3391` |
| `LEARNOVA_A11_7F_A11_8A_TRANSITION_20261207_174825_673208.txt` | SUCCESS | `4AA7BCB8D755A1E1413BF5A70194F8298A28ACD3821B7049C043F5CFE228BD09` |
| `LEARNOVA_A11_8B_CONNECTIVITY_REGRESSION_20261207_175531_052774.txt` | SUCCESS | `3419A7E383D6180E4B0610A9B848C0CC88B31645621F188D14DFD5D1C02C050C` |
| `LEARNOVA_A11_8E_A11_9A_TRANSITION_20261207_180628_526774.txt` | INTERRUPTED | `4439EC75B172A21B7617FB1D341526BF091E661700D8D4BB362403B1F7DE893B` |

### Current application source checkpoints

The following source fingerprints supersede older hashes for the same paths without invalidating historical evidence.

| Source path | SHA256 |
|---|---|
| `ai_engine/__init__.py` | `D75F32FB61740245D9685D63E574ADF930EC11F71A155762A093FF320E3642DF` |
| `ai_engine/common/__init__.py` | `E3B0C44298FC1C149AFBF4C8996FB92427AE41E4649B934CA495991B7852B855` |
| `ai_engine/common/course_config.py` | `8D976627A941F5AA42AEB7028B8F62ADC57658EA18A1D3BB86AD9F50AE7E8BF6` |
| `ai_engine/common/schemas.py` | `306454BC51414D4ADB121B988AD4D66FF1071291B5573FD544D80DEE86BF3C7E` |
| `ai_engine/learner_analysis/__init__.py` | `E3B0C44298FC1C149AFBF4C8996FB92427AE41E4649B934CA495991B7852B855` |
| `ai_engine/learner_analysis/analysis_pipeline.py` | `584A2E0CF1B0321EDDB4884523F2114D05466B70CF1AE0B536BE1E20C7C2F890` |
| `ai_engine/learner_analysis/diagnostic_report.py` | `A65A778D815163D070BC1DDEAFA3B10AE8A2AC4B1E211C332682E24090D39ACE` |
| `ai_engine/learner_analysis/diagnostic_workflow.py` | `15C5B611C25AE4F2AFC88FCCF340A7100318DDFDFC20EC7ED954E2E04A61556D` |
| `ai_engine/learner_analysis/knowledge_gap.py` | `4CBDFFD038E6D96E791FE7B57AFE9E94D50BAB88343A65FE2456F9ECA88FB7FE` |
| `ai_engine/learner_analysis/mastery.py` | `72A9F487DEF5B20BA7A6577D187D57E9B70D6D19433F86E76BEDC4C6B73CAD1F` |
| `ai_engine/learner_analysis/performance_analysis.py` | `CA5710D98D7999483B0C49DB04D65B30F5F1AED79A7C60525AEC1B5BCA277CCD` |
| `ai_engine/learner_analysis/profile.py` | `239308F471C7442A24502E6A682341380752C7AE00C810885FFEA0A45743BE62` |
| `ai_engine/learner_analysis/progress_tracking.py` | `478DBEF2C982CEFA200D9364B2EB03ADC0D914A09A0C1FA63C00CF5553C217D1` |
| `ai_engine/llm/__init__.py` | `1E2BECA22E434DB40062EB3EA97B2D9058174B16B16AD34850C8EA0FF5344E61` |
| `ai_engine/llm/ai_explainer.py` | `BAD795242F53B134780E434ABF963CE9DA59B6DCF6F8B60D4D9DE66FD244C9A3` |
| `ai_engine/recommendation/__init__.py` | `B80F0D382F6700F674BA5EC33130D3BEB5CABE999DAE646C3D6527531EA9E439` |
| `ai_engine/recommendation/adapter.py` | `5EB5A5F4B189136EA907A440BBA9AC25BFF7A54BC076FA05B9E0B890F5B9D9E6` |
| `ai_engine/recommendation/adaptive_learning.py` | `B6DA2D80ED9E18A02EC035976A011C762843F4C95C772865FE6FDAC701D86933` |
| `ai_engine/recommendation/config.py` | `BF63F30033DF03431767491DCBD5DFF0F93527449503B4835A4ACF978A03E20A` |
| `ai_engine/recommendation/plan_adapter.py` | `0B50C8DCE939C1B8C64512D8AD13040F333A39AB29DBB6B15930C47EBAE0DD75` |
| `ai_engine/recommendation/reason_text.py` | `AB28DCF244C138A7AD7D4A8FCC0C3C208E48F30E386F7820716EA17E447C2372` |
| `ai_engine/recommendation/study_planner.py` | `069CEDD2A83FC8B460340124E780375224B478EFF367B96FE0FBCE1E44B18BB0` |
| `ai_engine/recommendation/topic_recommender.py` | `E6318E9BFCA1E76F964B29F85194DFF3403551CDD8DB2E85356E76160AF8C27F` |
| `assessment/__init__.py` | `E3B0C44298FC1C149AFBF4C8996FB92427AE41E4649B934CA495991B7852B855` |
| `assessment/question_management/loader.py` | `37D1FD51443CA6E30EF37B0F95112E07F7AFD656C2BA0C0D890AC86D5F8892CF` |
| `assessment/question_management/validator.py` | `0E38BFB9B74E9426CFCD024334AFCF38FFAEE8E230B21D4B81D36542078B8A59` |
| `assessment/scoring/__init__.py` | `E3B0C44298FC1C149AFBF4C8996FB92427AE41E4649B934CA495991B7852B855` |
| `assessment/scoring/evaluator.py` | `BB9D3768511E05C55BF2F656C63FE389FE0C0ADEFC3DC8BFB0621521A1C1766E` |
| `assessment/scoring/exam_manager.py` | `808ADFDD5DA9F205278CBE8AB5316164AF3EF7A1E95EA1BC0093A8DF5857F4C7` |
| `assessment/scoring/initial_assessment.py` | `33B1A334EA5C36FB11A603A8FE24B5F9BC99F77F7F0FF2808C6781F7279A93C2` |
| `assessment/scoring/quiz_generator.py` | `106390550F4DD4AD8B8FD526C28D6A2AA6C899A24657A05F2D84AAC3607AD628` |
| `assessment/scoring/score_quiz.py` | `48F2AC5B79C6332C8A08F8A90DDDA191FA129546BB1768A93DEEA74CC1859C1D` |
| `assessment/scoring/targeted_revision.py` | `FD9AC0EDCEA9E2829DF8E4D453CFB477531074B4B248134CDEEFA70864E9FD14` |
| `backend/app/__init__.py` | `E3B0C44298FC1C149AFBF4C8996FB92427AE41E4649B934CA495991B7852B855` |
| `backend/app/core/__init__.py` | `E3B0C44298FC1C149AFBF4C8996FB92427AE41E4649B934CA495991B7852B855` |
| `backend/app/core/config.py` | `316CD89B4E975875B7AB14034EA06BE21D67D4D3CD602974C43560418C89920E` |
| `backend/app/core/security.py` | `AFBE678B006A54DB1089BB826786015E98348A34DAD4A0EA60D034E01DCFCC5B` |
| `backend/app/db/__init__.py` | `E3B0C44298FC1C149AFBF4C8996FB92427AE41E4649B934CA495991B7852B855` |
| `backend/app/db/database.py` | `D63FC09CBE2E597D3E6DFF7C569ECE83C437DD8562A2A3825B92EEFDF1BA65D2` |
| `backend/app/main.py` | `5B4D67AF957ADA6E37B066094885799775B621B578B5D095E3D59C3D72169750` |
| `backend/app/models/__init__.py` | `717B2ECE4C196D0820257E6BD853770B681C4598A7623C69A3C1E07EDB0A2115` |
| `backend/app/models/ai_conversation.py` | `65A4D7B7372ED31A31C529DAA11A44C30071A2649C08428DE5DD82E58C9123D8` |
| `backend/app/models/ai_message.py` | `071854EB9E99549DB2FBDE2EE9071FB89CF8B345FEAABA5DCBD8CE6FEE748829` |
| `backend/app/models/ai_practice_attempt.py` | `2DF12B7CECF7FEC4DC907338C4D424FF42EC28BB1667D2823F6EFEFB0AC32B57` |
| `backend/app/models/category.py` | `B544D0054C959BBAC0CED3AA294B8AEC86B2BF6DB5690BC66C7094AED3F48FFA` |
| `backend/app/models/course.py` | `F0E682A1287E1189F56685B059BD2E2CEEE6C364ED94840F3FAA2B188C3A3614` |
| `backend/app/models/course_enrollment.py` | `9B6BDE15D86C92AA999F678E428CF06A6FAA52F93AC94300D550897B371D08B6` |
| `backend/app/models/diagnostic_assessment.py` | `B8707A7C589118BDE2E222CD30E2E31040F07735E17A86304902128067656AE6` |
| `backend/app/models/exam_attempt.py` | `D268F549BEEA21A323DE3F2783D3810052DA58E15948F89501852C4944C234B1` |
| `backend/app/models/learner_analysis_snapshot.py` | `9F29CF42277C540503FBBD65A557033986047B093846C84F748DA002FDA95CF5` |
| `backend/app/models/learner_profile.py` | `04C53558D96CDB562421AA14DE69165D8EC22C10409C366EEF2758BA7DCE5A3D` |
| `backend/app/models/learning_material.py` | `872392B459617713A2A17B3F54B59F5BF822AE660C354CC623362A197AC5A38A` |
| `backend/app/models/learning_progress.py` | `813A206EDD8916399EB42D4FA685072A191AAF38E903E90FD740384425D3730A` |
| `backend/app/models/question.py` | `3F3462B46740C6FD0237B1EA1CE63BB45EB060E4C5A1D1E115917D3F1DAC6F95` |
| `backend/app/models/quiz.py` | `3D9A550B70E206C2AD812CD61A99CC5CAAB1B1B437C6B04E34968DBCB17F4845` |
| `backend/app/models/quiz_answer.py` | `8FCE0C602BAC279F6D4081D8DF780EF1CF901796505F94E7F305A806A70D97AD` |
| `backend/app/models/quiz_attempt.py` | `9BD9B59886C49D62FCB0C1238A091BA6570FED4C0B3802064B5EB46321BBE991` |
| `backend/app/models/recommendation.py` | `1185CB5D09DB56DB484750CCC391E982B98B326D90784E73C26785B4B02B98D8` |
| `backend/app/models/targeted_revision_answer.py` | `4D9F94256BC5E89B818FCB06C467577EEF665A84D06F0453AA00ACEB81534911` |
| `backend/app/models/targeted_revision_attempt.py` | `6FE612F1E31C97C80A93933F30F4DCCBBFD4A1C0B457BA6962C51E53C1D7C074` |
| `backend/app/models/topic.py` | `1F0392119C1F510C2A5C9CFAF72286284002784152C87BFCC830AFD5E2183E64` |
| `backend/app/models/topic_mastery.py` | `65D33AAC6E941C5C0DA7C18BF3FE392596CB3E73D7D2D2A131B94519A63C9045` |
| `backend/app/models/user.py` | `F25398336BFDC2F06DEC17351AF8A554C8B3B90E2ACC8FCE43D99422D902079D` |
| `backend/app/routers/__init__.py` | `E3B0C44298FC1C149AFBF4C8996FB92427AE41E4649B934CA495991B7852B855` |
| `backend/app/routers/ai_learner_analysis.py` | `EBA20BDBC7A52D3FA738A35B560E9C694390863E1ACB6A7EB20AA1D1B6972EE7` |
| `backend/app/routers/ai_practice.py` | `0E3EE42136E5754A6FC4543A359492429049F07C71AB562EAE1FA882C6454FE9` |
| `backend/app/routers/ai_progress.py` | `4C3FACF55A21A1BF42DDCD92048406A17D3F35F134F871B839A3A8AD2C0C035D` |
| `backend/app/routers/ai_tutor.py` | `9F83B84447E43824E48D62A5187CC447B762B78861F5448FA3CB90585FC9CD93` |
| `backend/app/routers/auth.py` | `CDE9324246DE177032A43D427F97DF8303496954B585B586CACB3F651FAE5542` |
| `backend/app/routers/course_enrollment.py` | `92FC8F257DD04B7A835A4350FF95A04F07FA1CA6F8B197A9317D85B19F69B7D0` |
| `backend/app/routers/courses.py` | `FB966CB5E87630A565FB3286F35D88F210E79053BAA90578A41FD8D2E1AA74E5` |
| `backend/app/routers/dashboard.py` | `DF16BF7B27E1CEABCC181C4E06406EA1C9E81BF349CCD3AFB2CE4FBFDB3F762D` |
| `backend/app/routers/diagnostic_assessment.py` | `3DF8C9D53504769BB661169E1E0B8D37FE29DA86D14003B2C13A36C2E5DA48D7` |
| `backend/app/routers/exam.py` | `7780FB9A7E9F218541D739E1FDE49589F0ED8A41232A21157424640547CD3B31` |
| `backend/app/routers/learner_profile.py` | `9E5F333A9241307232C7F973BC425201B078BD35A65C9AE157680E973D377202` |
| `backend/app/routers/learning_material.py` | `EFE217EE8BD3A8B7706CD5B82E7B1093EF25D190AC616D45FD1C39358AD8A954` |
| `backend/app/routers/learning_path.py` | `743657188EE319C3EF30CFBDB8D1A6E472211B10FE0F30EEA1DBB57369E68C6E` |
| `backend/app/routers/learning_progress.py` | `F2E2A30086BEC36390E782C2B153CBF81E58586BC0A45C66C5CCA23114751A6A` |
| `backend/app/routers/quiz.py` | `1F62E75B7567795153559D05ACACFF53F444B4FE8A201A3E63639BA0BBB9DBF7` |
| `backend/app/routers/quiz_attempt.py` | `E1118071952ECB3562EFA60F8B04146E008488692C2619DC03FA92BFEC1D7015` |
| `backend/app/routers/recommendation.py` | `33DEA4E7275BACE24CCF377DE2FCEFF3B1158784B998E08AB0DAC5824948173A` |
| `backend/app/routers/targeted_revision.py` | `931CC51CD873CA493410F8D2C0A968EC8F12A20C97760C68BA1354C99B49F4E0` |
| `backend/app/routers/topic.py` | `1BA55F88578682FB4B4319963BA35724E29DF5B2B36D6CE596740CCD69582593` |
| `backend/app/routers/topic_mastery.py` | `89F3B59AF7442C2CB3E9FA8568032C8A7B9D79ACA42AC49F4B60959F8F123792` |
| `backend/app/routers/users.py` | `563571A67A324E0D78ACCF3D2BB82AD52154D0FAC4F207B1C6DA55B96DE2F84E` |
| `backend/app/schemas/__init__.py` | `E3B0C44298FC1C149AFBF4C8996FB92427AE41E4649B934CA495991B7852B855` |
| `backend/app/schemas/ai_practice.py` | `B43A0B290AEA76764A76789B6605EDE47E0EA08E408C4DD4C95CFA0F5D60BCEC` |
| `backend/app/schemas/ai_tutor.py` | `E79387031DEF2E87093DB62A08D7C23B69983F5546D48F6062E5D2501BC8AA45` |
| `backend/app/schemas/course.py` | `4A796DCB17ACB7F8EA73F304B0CC1AD9FCE76FFEA2D0161BF7A0418FDB32E25F` |
| `backend/app/schemas/course_enrollment.py` | `1AB38AD1DEED839D294C2599AF3FB77B15DAFAB0784B898BE00CB70CA6D0A70E` |
| `backend/app/schemas/dashboard.py` | `B38637BD41F006E884CCB57044EAE8BFCD98C63D83CCB40DC97FA10ACFC41CE8` |
| `backend/app/schemas/learner_profile.py` | `0BA63499C67443C372BAF4BC63C2CE87C55289FF24E8E50C2BBF6EDF81409497` |
| `backend/app/schemas/learning_material.py` | `0C84D31A0D703CB1DF69F8920BA347549CCC0762C229152682F1E5E85450F8CE` |
| `backend/app/schemas/learning_progress.py` | `D5C3C6D0A62908C4913AB064641F804A7F43673D49660362D1E240C627576546` |
| `backend/app/schemas/question.py` | `E0556B7FA3AAA257F70D18D98F21EE285EE0AF3869B7D0CCC6D302FB7D5987AD` |
| `backend/app/schemas/quiz.py` | `F41FDD349EED529617540024EF51442FD2E12F261E390874016BA59C46DC29A7` |
| `backend/app/schemas/quiz_attempt.py` | `57FAAFDEFC07D27D8779DE91A6A0CA2BAF60478D613832AFC6845EAC76D72D55` |
| `backend/app/schemas/recommendation.py` | `C279968EEC3150037F454DE8F54A2AB3119AA1118038282DDE3E79A1F649F0CD` |
| `backend/app/schemas/targeted_revision.py` | `B7963435159A6D1761D9CFB8A1E4E6E7E927F9F8287FE2671F3506DBBAAFF568` |
| `backend/app/schemas/targeted_revision_attempt.py` | `3D8387294DC046434D75423EC76D13FB8452F19E711EC6FFAC4B3E966B9B9294` |
| `backend/app/schemas/topic.py` | `0B0B346C30AD977E8B8DE4FE480D8034692C4795ADDEE20CCA1DDF12216B4CC8` |
| `backend/app/schemas/topic_mastery.py` | `3AEFFD10AFFEB31C848F16870DE736D016E07F007CE629F7DBA0D957B211D34E` |
| `backend/app/schemas/user.py` | `866DFA2EE7C62CEE6304A7622B73103BACCC3C5069E87BC0797D753BCFD41592` |
| `backend/app/services/__init__.py` | `E3B0C44298FC1C149AFBF4C8996FB92427AE41E4649B934CA495991B7852B855` |
| `backend/app/services/ai_learner_analysis_service.py` | `33F458E7D61F9F3ECCD64F7D30A33F9B1ED69DF6D7A84F0B0CDE6C62122201EB` |
| `backend/app/services/ai_practice_quiz_engine.py` | `900482975AD418D4D9393E299770880609059726995412F813A5E54AE08C6209` |
| `backend/app/services/ai_practice_service.py` | `83E31773C9CEB93EA956A604DDF1117FF20434C8BAE7E6E503C9FD1CA3306D7E` |
| `backend/app/services/ai_progress_service.py` | `2A68900CC2B3F27010869E754D356D49F3B6071486D05368A297D66069B77969` |
| `backend/app/services/ai_provider.py` | `6398D194551DED44448C22C5D556C7CE8B15AD71F459D0470B9622F03DFFC7ED` |
| `backend/app/services/ai_recommendation_context_service.py` | `25668472D5B8FD3E99C148DA59303DF70F849149AE69A585C03067B92EF3A7A9` |
| `backend/app/services/ai_study_plan_service.py` | `723341629C37C0AF0A26445DABF847C47FEE7C2CDED586DD61E9633D54E75683` |
| `backend/app/services/ai_tutor_service.py` | `1C4BB94820766416C547A22B87CDD3572E9189E3F1EB3AC82B3F209372A1DD69` |
| `backend/app/services/course_enrollment_service.py` | `58C0A15170B41327DC1EAEBE986F7D2ED90E605EE0E178DEEC22030749884ED2` |
| `backend/app/services/course_service.py` | `83DEAFB9F8F194AE6943CF93C83A58B0388DC22A135C78A87055167BEBFF2D21` |
| `backend/app/services/dashboard_service.py` | `F723E2B2E0AE875DF88EEC4364B93D4F49240032D0845FC7966BC0E8E390A391` |
| `backend/app/services/diagnostic_assessment_service.py` | `0BCE9E591F7C4EB5A7C15F0E7611D25D69115C41FC0201CA9AE6822EA86D2A27` |
| `backend/app/services/email_service.py` | `C37164E4E5B62BA0B6C4940897765CFD489F05252787502D030A34B8F4A1D611` |
| `backend/app/services/exam_result_validator.py` | `CCCC85EB611FDB7C321980BF329B842CE6C174920CA90FF7548D3145DF9B4476` |
| `backend/app/services/exam_service.py` | `45D53467A01AC119BAA470170A592EA7E56E5D8AABD2E81176A11C82A7E70821` |
| `backend/app/services/learner_profile_service.py` | `20CE860232F72A93F2DC24E8C7BA58CB3699EC13247FE07042E8A2618AF10976` |
| `backend/app/services/learning_material_service.py` | `15E7FE888EFB6C5E5DCD50FC801707828B8004FB006EDBA3760CB910FCC57A37` |
| `backend/app/services/learning_progress_service.py` | `3F5C5402270FCA21DD6785B32ECD61EDAF69C51EED603949E1D73FB112671F5A` |
| `backend/app/services/question_service.py` | `7C02D3DECAA4F344D30C5E8EA8EF8BD3C51A11D410132190FBAF4E96BE6A5D4F` |
| `backend/app/services/quiz_attempt_service.py` | `E85120C6F061C72871166FE3F8063F3E9B2441A9DE8A90792D7870CE3343B799` |
| `backend/app/services/quiz_service.py` | `3D583BBA605B63F4B8FFB679AA7AF17090164628E1A52BAC0A3FEE6854592540` |
| `backend/app/services/recommendation_lifecycle.py` | `4B273102111370C1A0348BB5939BEA7D0C0E5E1C2142F39686B7CAF50C740611` |
| `backend/app/services/recommendation_service.py` | `5C12D97E6053C019AEEB4998A0F21A3DA9A364B15E887478599E2423C8D8F38B` |
| `backend/app/services/targeted_revision_service.py` | `2A507925E4D0D64763116DD101D2D3A32CB53F3DBF401ABBB5F212C93C21E8DD` |
| `backend/app/services/topic_mastery_service.py` | `6164299C3670F59FF2EE03A07A771B3D682ADDF17119E189BF70A8F4CBE45DC2` |
| `backend/app/services/topic_service.py` | `CF201DF0C93149F81EB47CACC5B9B693FD5B9F901DC20FBF34C1D23757121952` |
| `backend/app/services/user_service.py` | `27720143E54D6FDFD33E29ED75ED3182452BFB24814FDDD2614FD40D375D3672` |

### Accepted isolated database checkpoint

- Database: learnova_integration_test.
- Migration revision: a113b2a9e701.
- Accepted table row fingerprints: 23.
- Original database: neondb; activation and migration deployment remain unauthorized.
- Fingerprints below are inherited accepted evidence, not newly queried during A11.9B.

| Table | Accepted row-content SHA256 |
|---|---|
| `ai_conversations` | `83fad0e772f9441ade145ed31e2374c0c6d43ddcddf2d734aa34711e5bd169bf` |
| `ai_messages` | `48141e60597fee7214d80fd868619238764c74f6610e8321a75a2dec332fe0a2` |
| `ai_practice_attempts` | `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945` |
| `alembic_version` | `4f53d8a4c940a90f10cec9f87e6b0257be7cd13874b0d3b56c67c5925e679f35` |
| `categories` | `39dcd957414fb5f802afcfd1c048e0bf6214cf4c740c2bd815f93ef43e35e0cc` |
| `course_enrollments` | `3d8bd90e0f0ac3da070fda529bb8b7683df0410d5cc2b23818394d8865eced27` |
| `courses` | `abfdbe5ac59f1a0cfb104bb67a0db213fb333f92dde396193b2052133cfacd3a` |
| `diagnostic_assessments` | `9fa27c98b8a4713168fe4ac58f14f05f0d579940cca9c19e08cf5f56ca8d571f` |
| `exam_attempts` | `939bfc0f6d0c31d5a537e94c3cdf1f3102c440af2f26481e46c00895c01a31ec` |
| `learner_analysis_snapshots` | `093932b5be98c41f2e52e800b208e6c177bbdf4afd4368638878b493286505d3` |
| `learner_profiles` | `f66c5b1e6dd257c5008294937496752a6e2c8322d74c99bbbceca653c4a379c2` |
| `learning_materials` | `b0bfeeb2264a0c195d6df9a204335ee34d33b92460cf8e8194f5704b5e799354` |
| `learning_progress` | `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945` |
| `questions` | `5d75143ffdd9794304d881feb8bfc2a84c6f5ffe17f9d116512a0e4a7ec1f7e9` |
| `quiz_answers` | `7f8d6679c120912c2b21d937eb05126b8d298b4b3cf024af907af1b7171305ca` |
| `quiz_attempts` | `4d13676c8f73ddd6ba73a32d799c706776baa4edd14f5bd2104175566568ca22` |
| `quizzes` | `6c800e5bd94c57e12dcf3762bb39b360742af634d3cae293f4db738f41ac8492` |
| `recommendations` | `dc8375dcd88faca956c7de031a753df5f9eef96f3e36db7d80d6a75398e89b8c` |
| `targeted_revision_answers` | `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945` |
| `targeted_revision_attempts` | `28a345d297454f4c0b66636a1a534c3de97e1892f4475e9d05bab95d0eff70e1` |
| `topic_mastery` | `cf99d78675f7ff01aa8abe523b98a0c56937c5f6e7bd26dbe979ff6bf6a6c250` |
| `topics` | `81d673ffda56b9a59e851e0b062beb01b1321355f6dc39538a4f252206296bc1` |
| `users` | `bffcbb11093aa227fb2e9fc1ddd3b8a0dd08989f1386bc27c884d40966f5ff0b` |

### Remaining limitations and deployment boundaries

- Static connectivity does not establish every execution branch.
- Focused authenticated integration used a Python course fixture.
- Nine prerequisite mastery records were prepared as rollback fixtures.
- Selected-topic mastery transitions came from actual authenticated quiz submissions.
- Real authentication used a rollback database dependency override.
- Examination regression used all-correct answers.
- A low examination score reducing planning mastery was not independently established by A11.8B.
- PostgreSQL sequence restoration was not established.
- Live external AI provider requests were outside A11.8B.
- Original database compatibility and activation remain pending.
- Curriculum metadata completeness and learning material coverage remain separate concerns.
- Frontend integration and end-to-end verification remain pending.
- Original database historical mastery and examination reconciliation remain pending.
- Clean-environment dependency installation and complete migration deployment verification remain pending.
- Examination non-prefix topic completion versus syllabus-prefix selection policy requires separate review.
- Learning material and personalization metadata coverage are not expanded by A11.
- Legacy incomplete targeted revision snapshots were not historically backfilled.
- Standalone partial-answer and foreign examination-history semantics are not universally certified.
- Live generated explanation accuracy, explicit fallback provenance and provider performance remain outside A11 acceptance.
- Concurrent profile and enrollment modifications and every connection-loss failure boundary remain outside verified scope.
- Historical verification scripts are not equivalent to a complete maintained automated regression suite.
- Static and runtime connectivity acceptance does not establish full production readiness.

### Next integration roadmap

A11.9C: independently verify the permanent audit append, backup, evidence chain, finding register and repository integrity.

A12: inspect current frontend contracts and connect existing screens to accepted backend behavior. Include profile onboarding, diagnostic assessments, ordinary quizzes, adaptive practice and explanations, academic progress, targeted revision, stage examinations, recommendations and conversational tutor.

A13: verify complete learner journeys, course and ownership isolation, persistence, error handling, adaptive feedback and authorized deployment readiness.

No original database migration, historical recalculation or production deployment is authorized by this documentation checkpoint.

<!-- END_LEARNOVA_A11_FINAL_CHECKPOINT_V1 -->
