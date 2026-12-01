# Project Plan
**Project:** Campus Companion
**Team members:** Kaden Sawyer, Laila Raines
**Advisor:** Professor Yu Zhao
**Plan date:** 2026-11-19 (revised from the 2026-11-18 draft: backend and frontend split, development starting over winter break, A2 as a stretch goal)

This package covers Assignment #5 (Task List) and Assignment #6 (Milestones, Timeline, and Effort Matrix). The task list is also in [Tasklist.md](../Tasklist.md) at the repository root.

**Planning basis**

- **Division of work (decided 2026-11-19):** Kaden builds the server: C1 to C7, G1 to G4, the data model, and the deployment. Laila builds the A1 Mobile app, which is the main product, and leads testing. The A2 Web app and admin portal is a stretch goal (T25). Until it exists, admins (both members during the capstone, D-04) approve, deny, and revoke club requests through the admin endpoints on FastAPI's built-in /docs page. This replaces the owners proposed in D2 Part 2.1.
- **Implementation window:** development starts over winter break, Monday 2026-12-14, after UC's fall exam week (2026-12-06 to 2026-12-12). The spring semester runs from Monday 2027-01-11. The feature freeze is Sunday 2027-04-11 and the showcase is Tuesday 2027-04-13. Spring classes end 2027-04-23 and finals run 2027-04-24 to 2027-04-29, after the showcase (UC Registrar, 2026–2027 academic calendar).
- **Capacity:** 6 hours a week each over winter break (2026-12-14 to 2027-01-10, 24 hours), 10 hours a week each in the semester, 4 hours in the week of 2027-02-22 (midterms), and 0 in spring break (2027-03-15 to 2027-03-21). MLK Day (2027-01-18) is a day off, but that week keeps 10 hours and the weekly meeting moves within the week. Neither member has a co-op rotation or planned absence from 2026-12-14 to 2027-04-13 (confirmed 2026-11-19).
- **Hours available:** 124 hours of task time per member (24 in winter break and 100 in the semester), plus the protected blocks PB1 (4 hours), PB2 (10 hours), and PB3 (4 hours), which hold no tasks.
- **Estimates:** each task has optimistic, most likely, and pessimistic hours (O/M/P), combined as (O + 4M + P) / 6. Every task carries a 17% buffer on top. Each task is 4 to 16 hours, about one to two weeks of one member's time. A calendar span longer than two weeks includes the holidays, a protected block, spring break, or waiting on an FF predecessor.
- **Scheduling:** tasks were placed week by week in dependency order, using each member's weekly hours. A task may start in the week its predecessor finishes. Start and completion dates are the Monday and Sunday of the first and last weeks with hours on the task. FS means the predecessor must finish before the task starts. FF means the predecessor must finish before the task can finish: Laila builds a screen against the API contract in the Technical Specification 3.3 with sample responses, then connects it once the endpoint is done.



## 1. Task List
T1. Develop the FastAPI server skeleton with G3 Configuration (settings checked at startup, secrets only in the host's settings) and G4 Logging (one JSON line per request, with no course names, emails, or push tokens). Owner: Kaden.

T2. Develop the A1 Mobile app foundation: Expo development builds on one iPhone and one Android phone with a test push (D2 Q2), navigation, the Supabase sign-in session, and a /v1 API client with types generated from the server's API description. Owner: Laila.

T3. Develop the Supabase PostgreSQL migrations for the 13 tables of the D1 data model and the D2 additions, with row level security on every table. Owner: Kaden.

T4. Develop the A1 Mobile app first-run and settings screens: UC-email sign-up and sign-in, consent, the interest picker, consent withdrawal, account deletion, and sign-out. Owner: Laila.

T5. Develop the C5 Club Categories migration of the 23 GetInvolvedUC categories, GET /v1/categories, and the methods that validate, set, and resolve club and event categories. Owner: Kaden.

T6. Develop the G1 Authentication request checks (login token, confirmed UC email, admin role) and the C1 Information Check account endpoints for the student record, consent, interests, and account deletion. Owner: Kaden.

T7. Develop the Test Plan seed data for the D1 data model (200 events across the 23 categories, 3 student schedules, and the test accounts) and the M-05 script that checks C3 Event Check suggestions for overlaps. Owner: Laila.

T8. Develop the C1 Information Check schedule PDF reader and POST /v1/schedule/import, checked against 5 sample UC schedule PDFs with answer keys (D2 GAP-9). Owner: Kaden.

T9. Develop the A1 Mobile app schedule import, review, and manual entry screens, showing each import error as a highlighted field, a message, or the manual entry offer. Owner: Laila.

T10. Obtain E1 Open Map Data for the 62 Uptown West buildings (uptown_west_buildings.csv and OpenStreetMap paths) and develop the C2 Route Planner map import and walk table, checked against 10 timed walks. Owner: Kaden.

T11. Document and deploy the server that runs C1 to C7 and G1 to G4, with a staging Supabase project, to the host chosen for D2 Q1, always awake and over HTTPS, with setup steps in the README. Owner: Kaden.

T12. Develop the C1 Information Check schedule save (PUT /v1/schedule/courses through replace_courses), the saved-course list, and the building search (GET /v1/buildings). Owner: Kaden.

T13. Develop the C4 Club Check club request endpoints and the admin endpoints that list, approve, deny, and revoke requests, used through FastAPI's /docs page until A2 exists. Owner: Kaden.

T14. Develop the A1 Mobile app Today screen and route map: each day's walking legs, with each leg's path drawn by MapLibre React Native on OpenFreeMap tiles (E3) and the OpenStreetMap credit. Owner: Laila.

T15. Develop the C2 Route Planner walk lookup and GET /v1/schedule/routes, returning each leg's gap, walk time, distance, status, and path. Owner: Kaden.

T16. Develop the C6 Event Classifier endpoints that post, list, open, and cancel events (save_event, publish_event, cancel_event) and list_candidate_events() for I6. Owner: Kaden.

T17. Develop the C3 Event Check fit check and GET /v1/events/suggested, using C2's walk times and C6's candidate events. Owner: Kaden.

T18. Develop the A1 Mobile app club head screens: request verification and its status, post an event, and list the club's events with interested counts and a confirmed Cancel. Owner: Laila.

T19. Develop the C7 Interest Finder notice worker: claiming notification_job rows, finding interested students, and count_interested(). Owner: Kaden.

T20. Develop the A1 Mobile app event screens (For you, All events with a category filter, and event detail), notification permission and device registration, and opening an event from a notice. Owner: Laila.

T21. Develop the G2 Notifications device endpoints and Expo push delivery with retries, checked on a physical iPhone and Android phone within 60 seconds. Owner: Kaden.

T22. Test the A1 Mobile app schedule, map, and event screens with VoiceOver and TalkBack against NFR-10, and fix what fails. Owner: Laila.

T23. Validate the A1 Mobile app student flow (I1 to I4) and the I6 link to the club side end to end on staging, with five student volunteers and two club heads. Owner: Laila.

T24. Test C1 to C7, G1 to G4, and the A1 Mobile app against the 69 Must test cases and the D2 edge cases on staging, and update the traceability matrix in the Requirements Document. Owner: Laila.

T25. Develop the A2 Web app and admin portal's admin pages (pending requests, approve, deny, revoke) in React and Vite, as a stretch goal started only if IM-06 is met. Owner: Kaden.


## 2. Milestones List
- Major milestones are marked MAJOR. Each has a protected block in the week or days before it (section 3).
- Course deliverables are C-01 to C-16, numbered by their course assignment where known. Completed items give the date their final files were committed to the repository.
- Implementation milestones are IM-01 to IM-09, one every two to three weeks from the start of winter-break development. Each is verified by the member who did not build it. TC and M numbers are the test cases and metrics in the Test Plan.

| ID | Milestone | What it demonstrates | Date | How it is verified | Verified by | Status |
| -- | --------- | -------------------- | ---- | ------------------ | ----------- | ------ |
| C-01 | Professional biography | Each member's background and goals for the project | 2026-09-23 | Graded; Professional_Biography.md in docs | Instructor | Complete |
| C-02 | Constraints essay | The legal, social, and diversity constraints the design follows (CON-01 to CON-05) | 2026-09-30 | Graded; Constraints_Essay.md in docs | Instructor | Complete |
| C-03 | User stories and use cases (Week 4) | US-01 to US-05 with acceptance criteria, which every requirement traces to | 2026-10-21 (PDF 2026-11-19) | Graded; User_Stories.md in the repository | Instructor | Complete |
| C-04 | Assignment 3: Team contract | Roles, meeting times, decision and conflict process, and the advisor | 2026-10-28 (PDFs 2026-11-19) | Graded; Team_Contract.md in the repository | Instructor | Complete |
| C-05 | Assignment 5: D0 high-level design | The seven components C1 to C7, the external systems, and their interfaces | 2026-11-11 | Graded; D0 merged to main (#9) | Instructor | Complete |
| C-06 | Assignment 6: D1 detailed design | The data model, the two core algorithms (C2 walk table, C3 fit check), the API contract, and the technology choices | 2026-11-11 | Graded; D1 files in Design_Diagrams | Instructor | Complete |
| C-07 | Assignment 7: D2 detailed design | Every component finished, with edge cases, traceability, and design rationale; this plan's modules come from it | 2026-11-11 | Graded; D2 files in Design_Diagrams | Instructor | Complete |
| C-08 | Assignment 11: Ethics statement | The project's privacy, security, licensing, attribution, and AI-use positions | 2026-11-12 | Graded; Ethics_Statement.md committed | Instructor | Complete |
| C-09 | Assignment 9: Requirements Document and Technical Specification | REQ-01 to REQ-20 and NFR-01 to NFR-12, and the design they trace to | Due 2026-10-30; PDFs committed 2026-11-18 | Both PDFs submitted; both .md files committed | Each member checks the other's copy; instructor | Complete |
| C-10 | Assignment 10: Test plan | TC-001 to TC-069 for the Must requirements, with metrics M-01 to M-15 | Due 2026-11-04; PDF committed 2026-11-18 | PDF submitted; test IDs match the traceability matrix | Instructor | Complete |
| C-11 | Assignment 12: Presentation draft and advisor feedback | A draft deck that the advisor has reviewed | Advisor meeting 2026-11-18; files committed 2026-11-19 | Feedback AF-01 to AF-04 recorded in Presentation/Advisor_Feedback.md | Professor Zhao; both members | Complete |
| C-12 | Assignment 8: Task List, Milestones, Timeline, and Effort Matrix (official #5 and #6, this package) | A dated, owned plan from the finished design to the showcase | Due 2026-10-28 (late); planned 2026-11-19 | One PDF with the six components in order; Tasklist.md in the repository root; this file in the Planning folder | Kaden and Laila | This submission |
| C-13 | Assignment 13: Oral presentation and peer review | The team can explain and defend the design in 5 minutes | 2026-11-25 (Day 3, slot 18) | Presentation given; peer review forms received | Instructor and peers | Planned |
| C-14 | Assignment 15: Project advisor feedback | The advisor agrees with the design and this plan | 2026-11-25 | Feedback recorded; any plan change logged in the notebook and in Tables 1 and 2 | Professor Zhao | Planned |
| C-15 | Assignment 14: Design report and notebook (Week 14) | The full design, with Tables 1 and 2 reproduced | 2026-12-02 | PDF submitted; the reproduced tables match this file | Kaden and Laila | Planned |
| C-16 | Assignment 16: Team survey | Each member's account of how the team worked | 2026-12-05 | Survey submitted by each member | Each member | Planned |
| IM-01 | Server and app skeletons run (T1, T2) | The server starts with checked settings and writes log lines; the app runs as an Expo development build on both phones and receives a push | 2026-12-27 | The server refuses to start without a required setting; the log-redaction unit test passes in CI; both phones open the build and receive a test push from Expo | Laila checks the server; Kaden checks the app on both phones | Planned |
| IM-02 | Foundation, sign-in, and consent working (T3 to T7) | 13 tables with row level security and the 23 categories on a fresh Supabase project; a UC-email student signs up on a phone, consents, and picks interests; seed data loads | 2027-01-17 | Migrations run on a fresh project; TC-013 to TC-018 pass; requests without a token get 401 and non-UC emails get 403 (M-11); 0 rows remain after account deletion (M-09) | Laila checks the server checks; Kaden checks the screens | Planned |
| IM-03 | Schedule PDF import and walk table working (T8, T10) | A 5-course sample PDF returns 5 course drafts within 10 seconds; the walk table covers the 62 buildings | 2027-01-31 | The server checks in TC-001 to TC-006 and TC-010 to TC-012 pass; M-01 is 10 s or less; M-02 is 90% or more on 5 real UC schedules; 10 timed walks are within 2 minutes (M-04) | Laila (she supplied the PDFs and timed the walks) | Planned |
| IM-04 | Schedule saved and walks returned on staging over HTTPS (T9, T11, T12, T15) | The phone imports, reviews, and saves a schedule on the staging server, and the routes endpoint returns each leg with its status | 2027-02-14 | TC-007 to TC-009, TC-019, and TC-020 pass on staging; a phone request succeeds over HTTPS; the host does not sleep; 0 secrets in the repository and its history (M-10) | Laila checks the server work; Kaden checks the import screens | Planned |
| IM-05 | MAJOR: Mid-project demo to the advisor (T13, T14, T16) | The student flow works on a phone from sign-up to each walk drawn on the map; on the club side, an admin approves a request in the /docs page and the club head posts, lists, and cancels an event through the API | 2027-02-28 (after PB1) | Live demo at the advisor meeting on Wednesday 2027-03-03; the TC cases for REQ-12, REQ-15, and REQ-16 pass; an event is listed within 5 s of posting (M-06); advisor feedback recorded in the notebook | Professor Zhao; both members | Planned |
| IM-06 | Server complete (T17, T18, T19, T21) | Every /v1 endpoint in the Technical Specification 3.3 works on staging; suggestions never overlap a class; notices reach both phones within 60 seconds; the club head screens are connected | 2027-03-14 | M-05: 0 overlaps over the 200 seeded events and 3 schedules (T7 script); M-07: 60 s or less on both phones over 10 events; the TC cases for REQ-10, REQ-17, REQ-18, and REQ-20 pass. Decides whether T25 starts | Laila checks the server; Kaden checks the club head screens | Planned |
| IM-07 | Mobile app feature complete and accessible (T20, T22) | Every A1 screen flow in D2 2.14 works against staging, and screen readers read every schedule and event field in order | 2027-03-28 | Every flow in D2 2.14 completes on both phones; M-13 is 100% on the VoiceOver and TalkBack run | Kaden runs the app flows; Laila runs the screen-reader pass | Planned |
| IM-08 | MAJOR: Feature freeze with all Must tests passing (T23, T24) | T1 to T24 are complete; all 69 Must cases pass with no open High defect; the volunteers find the suggestions useful | 2027-04-11 (after PB2) | The Test Plan section 6 pass criteria are met; M-14 is 4 of 5 or better; traceability statuses move from Designed to Tested; feature-freeze demo at the advisor meeting on 2027-04-07 | Kaden and Laila; Professor Zhao watches the demo | Planned |
| IM-09 | MAJOR: Showcase | The working system shown live to the course audience | 2027-04-13 (after PB3) | Smoke test of the 10 core cases on the demo phones that morning; staging reachable; live demo | Kaden and Laila | Planned |


## 3. Table 1: Timeline

**CP** marks the critical path (below). **Risks** are the IDs from section 6. Every CP task also carries R-02 (one person builds the server), every row carries R-01 (hours), and PB1 and PB2 absorb R-11 (scope changes). Hours are per task, and row values are rounded to 0.1 hour. The total row adds the rounded PERT hours (189.1) and takes 17% of that sum as the buffer, matching Table 2, so the buffer and total columns differ from the sum of their rounded rows by 0.2 hours.

| ID | Task | Owner | Start | Completion | Depends on | O/M/P h | PERT h | Buffer h (17%) | Total h | CP and risks |
| -- | ---- | ----- | ----- | ---------- | ---------- | ------- | ------ | -------------- | ------- | ------------ |
| T1 | Develop the FastAPI server skeleton with G3 Configuration (settings checked at startup, secrets only in the host's settings) and G4 Logging (one JSON line per request, with no course names, emails, or push tokens). | Kaden | 2026-12-14 | 2026-12-27 | None | 5/7/12 | 7.5 | 1.3 | 8.8 | CP, R-03 |
| T2 | Develop the A1 Mobile app foundation: Expo development builds on one iPhone and one Android phone with a test push (D2 Q2), navigation, the Supabase sign-in session, and a /v1 API client with types generated from the server's API description. | Laila | 2026-12-14 | 2026-12-27 | T1 (FF) | 6/10/16 | 10.3 | 1.8 | 12.1 | R-03, R-07 |
| T3 | Develop the Supabase PostgreSQL migrations for the 13 tables of the D1 data model and the D2 additions, with row level security on every table. | Kaden | 2026-12-21 | 2027-01-03 | None | 4/6/10 | 6.3 | 1.1 | 7.4 | CP, R-03 |
| T4 | Develop the A1 Mobile app first-run and settings screens: UC-email sign-up and sign-in, consent, the interest picker, consent withdrawal, account deletion, and sign-out. | Laila | 2026-12-21 | 2027-01-17 | T2 (FS); T6 (FF) | 5/8/12 | 8.2 | 1.4 | 9.6 | R-03, R-13 |
| T5 | Develop the C5 Club Categories migration of the 23 GetInvolvedUC categories, GET /v1/categories, and the methods that validate, set, and resolve club and event categories. | Kaden | 2026-12-28 | 2027-01-10 | T3 | 2/4/7 | 4.2 | 0.7 | 4.9 | CP, R-03 |
| T6 | Develop the G1 Authentication request checks (login token, confirmed UC email, admin role) and the C1 Information Check account endpoints for the student record, consent, interests, and account deletion. | Kaden | 2027-01-04 | 2027-01-17 | T1, T3, T5 | 6/8/13 | 8.5 | 1.4 | 9.9 | CP, R-03, R-13 |
| T7 | Develop the Test Plan seed data for the D1 data model (200 events across the 23 categories, 3 student schedules, and the test accounts) and the M-05 script that checks C3 Event Check suggestions for overlaps. | Laila | 2027-01-04 | 2027-01-17 | T3, T5 | 4/6/10 | 6.3 | 1.1 | 7.4 | R-03 |
| T8 | Develop the C1 Information Check schedule PDF reader and POST /v1/schedule/import, checked against 5 sample UC schedule PDFs with answer keys (D2 GAP-9). | Kaden | 2027-01-11 | 2027-01-31 | T6 | 8/13/22 | 13.7 | 2.3 | 16.0 | CP, R-05 |
| T9 | Develop the A1 Mobile app schedule import, review, and manual entry screens, showing each import error as a highlighted field, a message, or the manual entry offer. | Laila | 2027-01-11 | 2027-02-07 | T4 (FS); T8, T12 (FF) | 7/10/16 | 10.5 | 1.8 | 12.3 | R-05, R-09 |
| T10 | Obtain E1 Open Map Data for the 62 Uptown West buildings (uptown_west_buildings.csv and OpenStreetMap paths) and develop the C2 Route Planner map import and walk table, checked against 10 timed walks. | Kaden | 2027-01-25 | 2027-01-31 | T1, T3 | 7/10/18 | 10.8 | 1.8 | 12.6 | CP, R-06 |
| T11 | Document and deploy the server that runs C1 to C7 and G1 to G4, with a staging Supabase project, to the host chosen for D2 Q1, always awake and over HTTPS, with setup steps in the README. | Kaden | 2027-01-25 | 2027-02-07 | T6 | 3/5/8 | 5.2 | 0.9 | 6.1 | CP, R-08 |
| T12 | Develop the C1 Information Check schedule save (PUT /v1/schedule/courses through replace_courses), the saved-course list, and the building search (GET /v1/buildings). | Kaden | 2027-02-01 | 2027-02-07 | T8, T10 | 4/6/10 | 6.3 | 1.1 | 7.4 | CP |
| T13 | Develop the C4 Club Check club request endpoints and the admin endpoints that list, approve, deny, and revoke requests, used through FastAPI's /docs page until A2 exists. | Kaden | 2027-02-01 | 2027-02-21 | T5, T6 | 5/7/12 | 7.5 | 1.3 | 8.8 | CP, R-12 |
| T14 | Develop the A1 Mobile app Today screen and route map: each day's walking legs, with each leg's path drawn by MapLibre React Native on OpenFreeMap tiles (E3) and the OpenStreetMap credit. | Laila | 2027-02-01 | 2027-02-21 | T9 (FS); T15 (FF) | 6/9/15 | 9.5 | 1.6 | 11.1 | R-09 |
| T15 | Develop the C2 Route Planner walk lookup and GET /v1/schedule/routes, returning each leg's gap, walk time, distance, status, and path. | Kaden | 2027-02-08 | 2027-02-14 | T10, T12 | 3/5/8 | 5.2 | 0.9 | 6.1 | CP |
| T16 | Develop the C6 Event Classifier endpoints that post, list, open, and cancel events (save_event, publish_event, cancel_event) and list_candidate_events() for I6. | Kaden | 2027-02-15 | 2027-02-21 | T13 | 6/9/14 | 9.3 | 1.6 | 10.9 | CP, R-09 |
| T17 | Develop the C3 Event Check fit check and GET /v1/events/suggested, using C2's walk times and C6's candidate events. | Kaden | 2027-02-15 | 2027-03-07 | T15, T16 | 5/8/13 | 8.3 | 1.4 | 9.7 | CP, R-09 |
| T18 | Develop the A1 Mobile app club head screens: request verification and its status, post an event, and list the club's events with interested counts and a confirmed Cancel. | Laila | 2027-02-15 | 2027-03-14 | T4, T13 (FS); T16, T19 (FF) | 6/9/14 | 9.3 | 1.6 | 10.9 | R-09 |
| T19 | Develop the C7 Interest Finder notice worker: claiming notification_job rows, finding interested students, and count_interested(). | Kaden | 2027-03-01 | 2027-03-14 | T16 | 4/6/10 | 6.3 | 1.1 | 7.4 | CP |
| T20 | Develop the A1 Mobile app event screens (For you, All events with a category filter, and event detail), notification permission and device registration, and opening an event from a notice. | Laila | 2027-03-01 | 2027-03-28 | T4, T16 (FS); T17, T21 (FF) | 6/9/14 | 9.3 | 1.6 | 10.9 | CP, R-07, R-09 |
| T21 | Develop the G2 Notifications device endpoints and Expo push delivery with retries, checked on a physical iPhone and Android phone within 60 seconds. | Kaden | 2027-03-08 | 2027-03-14 | T19 | 5/8/14 | 8.5 | 1.4 | 9.9 | CP, R-04, R-07 |
| T22 | Test the A1 Mobile app schedule, map, and event screens with VoiceOver and TalkBack against NFR-10, and fix what fails. | Laila | 2027-03-22 | 2027-03-28 | T9, T14, T18, T20 | 3/4/7 | 4.3 | 0.7 | 5.0 | CP, R-10 |
| T23 | Validate the A1 Mobile app student flow (I1 to I4) and the I6 link to the club side end to end on staging, with five student volunteers and two club heads. | Laila | 2027-03-22 | 2027-04-04 | T9, T11, T14, T18, T20 | 5/7/12 | 7.5 | 1.3 | 8.8 | CP, R-08, R-10, R-13 |
| T24 | Test C1 to C7, G1 to G4, and the A1 Mobile app against the 69 Must test cases and the D2 edge cases on staging, and update the traceability matrix in the Requirements Document. | Laila | 2027-03-29 | 2027-04-04 | T7, T9, T11, T14, T18, T20 | 4/6/10 | 6.3 | 1.1 | 7.4 | CP, R-10 |
| | **Total, committed tasks T1 to T24** | | | | | | **189.1** | **32.1** | **221.2** | |
| T25 | Develop the A2 Web app and admin portal's admin pages (pending requests, approve, deny, revoke) in React and Vite, as a stretch goal started only if IM-06 is met. | Kaden | 2027-03-08 | 2027-03-28 | T17, T19, T21; go decision at IM-06 | 5/8/13 | 8.3 | 1.4 | 9.7 | Stretch, R-12 |
| PB1 | Protected block before IM-05 (midterm week; no tasks planned) | Both | 2027-02-22 | 2027-02-28 | | | | 4 each | | Buffer |
| PB2 | Protected block before IM-08: fix defects found by T23 and T24 and rerun failed cases | Both | 2027-04-05 | 2027-04-11 | T23, T24 | | | 10 each | | Buffer |
| PB3 | Protected block before IM-09: rehearse and smoke-test the demo phones | Both | 2027-04-12 | 2027-04-13 | IM-08 | | | 4 each | | Buffer |
| C-01 | Milestone: professional biography | Instructor | | 2026-09-23 | | | | | | Complete |
| C-02 | Milestone: constraints essay | Instructor | | 2026-09-30 | | | | | | Complete |
| C-03 | Milestone: user stories and use cases | Instructor | | 2026-10-21 | | | | | | Complete |
| C-04 | Milestone: team contract | Instructor | | 2026-10-28 | | | | | | Complete |
| C-05 | Milestone: D0 high-level design | Instructor | | 2026-11-11 | C-03 | | | | | Complete |
| C-06 | Milestone: D1 detailed design | Instructor | | 2026-11-11 | C-05 | | | | | Complete |
| C-07 | Milestone: D2 detailed design | Instructor | | 2026-11-11 | C-06 | | | | | Complete |
| C-08 | Milestone: ethics statement | Instructor | | 2026-11-12 | | | | | | Complete |
| C-09 | Milestone: Requirements Document and Technical Specification | Both; instructor | | 2026-11-18 | C-03 | | | | | Complete |
| C-10 | Milestone: test plan | Instructor | | 2026-11-18 | C-09 | | | | | Complete |
| C-11 | Milestone: presentation draft and advisor feedback | Professor Zhao; both | | 2026-11-19 | C-07 | | | | | Complete |
| C-12 | Milestone: this plan submitted | Both | | 2026-11-19 | | | | | | |
| C-13 | Milestone: oral presentation and peer review | Both | | 2026-11-25 | C-11 | | | | | |
| C-14 | Milestone: advisor feedback | Both | | 2026-11-25 | C-12, C-13 | | | | | |
| C-15 | Milestone: design report and notebook (Week 14) | Both | | 2026-12-02 | C-12 to C-14 | | | | | |
| C-16 | Milestone: team survey | Both | | 2026-12-05 | | | | | | |
| IM-01 | Milestone: server and app skeletons run | Both, each checks the other's | | 2026-12-27 | T1, T2 | | | | | CP |
| IM-02 | Milestone: foundation, sign-in, and consent working | Both, each checks the other's | | 2027-01-17 | T3 to T7 | | | | | CP |
| IM-03 | Milestone: schedule PDF import and walk table working | Laila | | 2027-01-31 | T8, T10 | | | | | CP |
| IM-04 | Milestone: schedule saved and walks returned on staging over HTTPS | Both, each checks the other's | | 2027-02-14 | T9, T11, T12, T15 | | | | | CP |
| IM-05 | Milestone, MAJOR: mid-project demo to the advisor | Advisor and both | | 2027-02-28 | T13, T14, T16, PB1 | | | | | CP |
| IM-06 | Milestone: server complete | Both, each checks the other's | | 2027-03-14 | T17, T18, T19, T21 | | | | | CP |
| IM-07 | Milestone: mobile app feature complete and accessible | Both, each checks the other's | | 2027-03-28 | T20, T22 | | | | | CP |
| IM-08 | Milestone, MAJOR: feature freeze with all Must tests passing | Advisor and both | | 2027-04-11 | T23, T24, PB2 | | | | | CP |
| IM-09 | Milestone, MAJOR: showcase | Both | | 2027-04-13 | IM-08, PB3 | | | | | CP |

**Critical path.** The dependency chain is T3 → T5 → T6 → T8 → T12 → T15 → T17 → T20 → T22 → T23 and T24 → PB2 → IM-08 → PB3 → IM-09. Kaden builds the whole server alone and has no spare hours from 2026-12-14 to 2027-03-14, so his other server tasks (T1, T10, T11, T13, T16, T19, T21) are on the path too. A slip in any of them delays T17 or T21, and T20 waits for both. Laila's earlier tasks (T2, T4, T7, T9, T14) are off the path. Her 8.4 spare hours in the weeks of 2027-01-18 and 2027-01-25 absorb about a week of slip, and their successors (T22 to T24) do not start until 2027-03-22. T18 must finish before T22 starts on 2027-03-22, with spring break between them. T25 has no successor.

For the milestone rows, the Owner column names who verifies the milestone (section 2).

**Protected blocks and calendar constraints**

| Item | Dates | Hours per member | Purpose |
| ---- | ----- | ---------------- | ------- |
| Fall exam week | 2026-12-06 to 2026-12-12 | 0 | No project work (UC calendar) |
| Winter break development | 2026-12-14 to 2027-01-10 | 6 a week (24) | T1 to T7 and the start of T8 and T9. The weeks of 2026-12-21 and 2026-12-28 hold the holidays. If this work does not happen, every CP task moves (R-03). |
| MLK Day | 2027-01-18 | 10 (the meeting moves within the week) | Day off |
| Midterm week, PB1 | 2027-02-22 to 2027-02-28 | 4, protected | No tasks planned; absorbs slips on T13, T14, T16, and T17 before IM-05 |
| Spring break | 2027-03-15 to 2027-03-21 | 0 | No planned work. T21 finishes the week before (R-04). |
| PB2 | 2027-04-05 to 2027-04-11 | 10, protected | Fix defects found by T23 and T24 and rerun failed cases before IM-08 |
| PB3 | 2027-04-12 to 2027-04-13 | 4, protected | Rehearse and smoke-test before IM-09 |
| Spring classes end and finals | 2027-04-23; 2027-04-24 to 2027-04-29 | None | After the showcase, so no effect on this plan |
| Co-op rotations | None | None | Neither member is on co-op from 2026-12-14 to 2027-04-13 |


## 4. Table 2: Effort Matrix
- Effort is in PERT hours, before the 17% buffer. The primary owner's column is marked with an *, and the primary owner carries the largest share of every task.
- The last column names what the second member does on that task.

| ID | Task | Kaden (h) | Laila (h) | Task total (h) | Primary | Second member's part |
| -- | ---- | --------- | --------- | -------------- | ------- | -------------------- |
| T1 | Server skeleton, G3 Configuration, G4 Logging | 7.5* | 0.0 | 7.5 | Kaden | None |
| T2 | A1 app foundation and development builds | 1.0 | 9.3* | 10.3 | Laila | Kaden generates the API types and allows the app's requests |
| T3 | Data model migrations with row level security (D1, D2) | 6.3* | 0.0 | 6.3 | Kaden | None |
| T4 | A1 first-run and settings screens | 0.0 | 8.2* | 8.2 | Laila | None |
| T5 | C5 Club Categories | 4.2* | 0.0 | 4.2 | Kaden | None |
| T6 | G1 Authentication and C1 account endpoints | 7.5* | 1.0 | 8.5 | Kaden | Laila creates the UC test accounts and runs the 401 and 403 checks (M-11) |
| T7 | Test seed data and overlap script (D1, C3) | 0.0 | 6.3* | 6.3 | Laila | None |
| T8 | C1 schedule PDF reader and import endpoint | 11.2* | 2.5 | 13.7 | Kaden | Laila collects 5 real schedule PDFs, with consent, and writes their answer keys |
| T9 | A1 import, review, and manual entry screens | 0.0 | 10.5* | 10.5 | Laila | None (Kaden's support is in T23 and T24) |
| T10 | E1 map data and C2 walk table | 8.3* | 2.5 | 10.8 | Kaden | Laila times 5 of the 10 sample walks and checks building entrances |
| T11 | Deploy the server and staging project | 3.7* | 1.5 | 5.2 | Kaden | Laila checks staging from both phones over HTTPS |
| T12 | C1 schedule save and building search | 4.8* | 1.5 | 6.3 | Kaden | Laila writes integration tests for the error codes her review screen shows |
| T13 | C4 Club Check request and admin endpoints | 5.0* | 2.5 | 7.5 | Kaden | Laila writes integration tests for club requests and admin decisions |
| T14 | A1 Today screen and route map | 0.0 | 9.5* | 9.5 | Laila | None |
| T15 | C2 routes endpoint | 4.2* | 1.0 | 5.2 | Kaden | Laila writes the leg status tests (TC-019 to TC-021) |
| T16 | C6 Event Classifier endpoints | 6.3* | 3.0 | 9.3 | Kaden | Laila writes integration tests for posting and cancelling |
| T17 | C3 Event Check suggestions | 7.8* | 0.5 | 8.3 | Kaden | Laila runs her T7 overlap script (M-05) |
| T18 | A1 club head screens | 0.0 | 9.3* | 9.3 | Laila | None |
| T19 | C7 Interest Finder notice worker | 4.8* | 1.5 | 6.3 | Kaden | Laila tests the worker with a stubbed Expo |
| T20 | A1 event screens and push | 0.0 | 9.3* | 9.3 | Laila | None |
| T21 | G2 Notifications and Expo delivery | 5.5* | 3.0 | 8.5 | Kaden | Laila measures notice timing on both phones (M-07) |
| T22 | A1 VoiceOver and TalkBack test | 0.0 | 4.3* | 4.3 | Laila | None |
| T23 | End-to-end validation with volunteers | 3.0 | 4.5* | 7.5 | Laila | Kaden runs the club-side flows and fixes the server defects found |
| T24 | Must test cases and D2 edge cases | 2.5 | 3.8* | 6.3 | Laila | Kaden fixes the server defects found and reruns their cases |
| | **Total, T1 to T24** | **93.6** | **95.5** | **189.1** | | |
| | **Share of hours** | 49% | 51% | 100% | | |
| | **Total with 17% buffer** | **109.5** | **111.7** | **221.2** | | |
| T25 | A2 admin portal (stretch) | 8.3* | 0.0 | 8.3 | Kaden | None |
| | **Total with T25, with buffer** | **119.2** | **111.7** | **230.9** | | |

**Capacity check**

| | Kaden | Laila |
| - | ----- | ----- |
| Task hours with buffer, T1 to T24 | 109.5 | 111.7 |
| T25 (stretch) with buffer | 9.7 | 0.0 |
| Hours available for tasks (24 winter break + 100 semester) | 124.0 | 124.0 |
| Unallocated after T25 (without T25) | 4.8 (14.5) | 12.3 |
| Protected blocks PB1 + PB2 + PB3, outside the 124 | 18 | 18 |

**Week-by-week check.** Each member's hours were placed week by week in the dependency order of Table 1, after setting aside the protected blocks, the fall exam week, and spring break. Every committed task finishes by its Table 1 date. Kaden has no spare hours in any week from 2026-12-14 to 2027-03-14; his first free hours come after T21, and T25 uses them. Laila's spare hours are 0.4 in the week of 2026-12-28, 3.1 in the week of 2027-01-18, and 5.3 in the week of 2027-01-25, while her screens wait on T8 and T12, and 3.5 in the week of 2027-03-29. She has none in the other weeks. A lost week for either member in a week with no spare hours moves a task, which is why R-02 and R-03 are rated High impact.

**If the team keeps 5 hours a week in the semester.** At 5 hours a week (2 in the week of 2027-02-22, none in spring break), plus the 24 winter-break hours, each member has 74 hours for tasks, against 109.5 and 111.7 needed, so about two-thirds of the work fits. Dropping T25 and the Should and Could requirements (REQ-13 revoke, REQ-19, NFR-08) still leaves more than 30 hours over per member. A 5-hour plan therefore needs a scope decision with the advisor, such as deferring notices (T19, T21, and part of T20). This plan does not make that cut on its own.

**Balance and rebalancing.** The columns are even in hours: 93.6 for Kaden and 95.5 for Laila (49% and 51%). Kaden owns 15 tasks and Laila 10, because the server splits into more and smaller modules. The columns are uneven in timing and in risk. Kaden is fully booked from 2026-12-14 to 2027-03-14 and carries the critical path; Laila's load peaks after 2027-03-14, when the screens connect and testing starts. The plan rebalances in three ways:

1. **Built in:** Laila spends 20.5 hours on server tasks writing integration tests, collecting sample PDFs, timing walks, and checking phones (T6, T8, T10 to T13, T15 to T17, T19, T21). That work would otherwise be Kaden's, and it means Laila knows the server code if she has to take part of it over.
2. **If Kaden falls behind:** if any Kaden task is a week or more late at IM-03, IM-04, or IM-05, Laila's spare hours go to Kaden's work first. She takes over the device endpoints in T21, since she builds device registration in T20, and T25 is dropped. PB1 absorbs the first 4 hours of slip.
3. **If Laila falls behind:** if T20 or T22 is late at IM-07, Kaden's 14.5 free hours after IM-06 go to T22 to T24 instead of T25.


## 5. Work Breakdown Structure
- **1. Foundation (winter break, 2026-12-14 to 2027-01-17)**
  - 1.1 Server foundation (G3 Configuration, G4 Logging, D1 data model, C5 Club Categories): T1 server skeleton, T3 migrations, T5 categories
  - 1.2 Sign-in and accounts (G1 Authentication, C1 Information Check): T6 request checks and account endpoints
  - 1.3 App foundation (A1 Mobile app): T2 development builds and API client, T4 first-run and settings screens
  - 1.4 Test data (D1 data model, C3 Event Check): T7 seed data and overlap script
- **2. Server: student pipeline (Kaden)**
  - 2.1 Schedule import (C1 Information Check): T8 PDF reader and import endpoint, T12 schedule save and building search
  - 2.2 Routes (E1 Open Map Data, C2 Route Planner): T10 map data and walk table, T15 routes endpoint
  - 2.3 Event suggestions (C3 Event Check): T17 fit check and suggested-events endpoint
- **3. Server: club pipeline (Kaden)**
  - 3.1 Clubs (C4 Club Check, with C5 from 1.1): T13 request and admin endpoints
  - 3.2 Events (C6 Event Classifier): T16 post, list, open, and cancel endpoints
  - 3.3 Notices (C7 Interest Finder, G2 Notifications): T19 notice worker, T21 device endpoints and Expo delivery
- **4. Mobile app (A1 Mobile app, Laila)**
  - 4.1 Student screens: T9 import, review, and manual entry, T14 Today screen and route map, T20 event screens and push
  - 4.2 Club head screens: T18 request, post, list, and cancel
- **5. Verification and release**
  - 5.1 Deployment (the server running C1 to C7 and G1 to G4): T11 deploy and document
  - 5.2 Testing and validation: T22 VoiceOver and TalkBack test, T23 end-to-end validation, T24 Must test cases and edge cases
- **6. Stretch**
  - 6.1 A2 Web app and admin portal: T25 admin pages


## 6. Risk Register

| ID | Category | Risk | Likelihood | Impact | Strategy | Mitigation | Owner | Trigger | Where it shows in Table 1 |
| -- | -------- | ---- | ---------- | ------ | -------- | ---------- | ----- | ------- | ------------------------- |
| R-01 | Team | The work does not fit the hours. T1 to T24 need 109.5 hours (Kaden) and 111.7 hours (Laila) with buffer, against 124 hours each, and only if both work 6 hours a week over winter break and 10 a week in the semester. | Medium | High | Reduce | Each member logs hours every Sunday in the notebook, and the totals are compared with Table 1 at each IM milestone. If hours fall short, cut in this order, agreed with the advisor: T25, then the Should and Could requirements (REQ-13, REQ-19, NFR-08). | Laila | A member logs fewer than 8 hours in a semester week other than 2027-02-22, or any CP task finishes more than 1 week after its Table 1 date | Every row; PB1 to PB3 |
| R-02 | Team | One person builds the whole server. Kaden owns all 14 committed server tasks and has no spare hours until 2027-03-14, so a lost Kaden week delays T17 and T21, which the event screens (T20) and all testing wait on. | Medium | High | Reduce | Laila works on 11 of the 14 server tasks (tests, sample data, phone checks) and reviews every server pull request, so she knows the code. PB1 absorbs the first 4 hours. If Kaden is a week behind, Laila takes over the T21 device endpoints and T25 is dropped (section 4). | Kaden | A Kaden CP task finishes 1 week or more after its Table 1 date | CP tasks T1 to T21; PB1 |
| R-03 | Team | The winter-break work (6 hours a week from 2026-12-14 to 2027-01-10, including the two holiday weeks) does not happen, which pushes T1 to T7 into January and delays every CP task. | Medium | High | Reduce | Start T1 and T2 in the first week, before the holidays. Send a short progress message each Sunday. If a week is lost, use the first semester week and drop T25. | Kaden | IM-01 is not met by 2026-12-27, or IM-02 by 2027-01-17 | T1 to T7 (2026-12-14 to 2027-01-17) |
| R-04 | External | Exams and other coursework cut into project weeks. Fall exams (2026-12-06 to 2026-12-12) and the midterm week of 2027-02-22 are planned for; other courses' exam dates are not yet known. T21 finishes the week before spring break, so a short week there moves IM-06. | Medium | Medium | Reduce | No tasks in fall exam week; midterm week is PB1; the 17% buffer absorbs one short week. Other exam weeks go into Table 1 once they are published. | Laila | A member expects fewer than 5 hours in a planned 10-hour week | T21 (2027-03-08 to 2027-03-14); PB1 |
| R-05 | Technical | UC schedule PDFs vary in layout, so the reader misses fields (D2 GAP-9) and T8 runs long. T9 and T12 depend on T8. | Medium | High | Reduce | Laila collects 5 real UC schedule PDFs in T8's first week. The review screen lets students fix missed fields, and manual entry is always offered (AC-01.4). | Kaden | Field accuracy below 90% (M-02) on the 5 real PDFs at IM-03 | T8, T9 (2027-01-11 to 2027-02-07) |
| R-06 | Technical | OpenStreetMap lacks some campus paths or names, so walking times are wrong or building pairs are unreachable (D2 EC-15, EC-16). | Medium | Medium | Reduce | T10 checks 10 timed walks and the share of connected building pairs. Missing paths are added by hand before the import, and names and short codes come from uptown_west_buildings.csv. | Kaden | More than 2 of the 10 timed walks are off by more than 2 minutes, or under 90% of building pairs are connected, at IM-03 | T10 (2027-01-25 to 2027-01-31) |
| R-07 | Technical | Push notices need Expo development builds and the Apple account (D2 Q2) and must arrive within 60 seconds. Problems would show up late, because T21 is the last server task. | Medium | High | Reduce | T2 sends a test push to both phones in December (IM-01). T21 is tested on physical phones. The event lists always show every event, so a missed notice does not hide an event (D2 GAP-6). | Laila | The test push fails at IM-01, or M-07 misses 60 seconds at IM-06 | T2, T20, T21 |
| R-08 | External | The host is not chosen (D2 Q1), sleeps, or a free plan pauses. Supabase's free plan pauses after a week without activity (D2 R-04), which could happen over spring break. | Medium | Medium | Reduce | Choose the host in T11, by IM-04, and keep the server always awake (about $7 a month, NFR-07). Open the staging app before every demo and after each break, and export the schema and seed data. | Kaden | No host chosen by 2027-02-07, or the staging project is paused at any check | T11, T23 |
| R-09 | Technical | Laila builds screens against the API contract before the endpoints exist, so a mismatch between the app and the server could show up late, especially in I6 and the event format. | Medium | High | Reduce | The app's types are generated from the server's API description (T2). The Technical Specification 3.3 shapes are treated as frozen and change only in a pull request both members review. The FF links in Table 1 make each screen finish after its endpoints. | Laila | Any breaking change to a /v1 response after 2027-02-14 | FF links on T9, T14, T18, T20; T16, T17 |
| R-10 | Team | A member is unavailable for a week or more because of illness or personal reasons. Neither member has a co-op rotation or planned absence between 2026-12-14 and 2027-04-13 (confirmed 2026-11-19). | Low | High | Reduce | The other member reviews every pull request. The README holds setup steps for the server and the app (T11). Each milestone is verified by the member who did not build it, so both know both sides. | Laila | A member misses a week without notice | T22 to T24; PB2 |
| R-11 | External | Advisor or instructor feedback (Assignments 12, 13, and 15) changes the scope after this plan is set. | Medium | Medium | Accept | Log each change in the notebook and absorb it in PB1 and PB2 first. Anything larger goes through the cut order in R-01. | Kaden | Feedback adds or changes a requirement | PB1, PB2 |
| R-12 | Technical | The A2 web portal is not built, so admins approve club requests through FastAPI's /docs page instead of a portal. | High | Low | Accept | During the capstone the two members are the only admins (D-04), and every admin endpoint still requires an admin login (403 not_admin). T25 adds the portal only if IM-06 is met. | Kaden | IM-06 is missed, or a High defect is open at IM-06 | T13, T25 |
| R-13 | External | Supabase's built-in email sender allows only a few confirmation emails an hour (D2 Q4, EC-49), which could block sign-ups during the volunteer sessions in T23. | Medium | Medium | Reduce | Decide Q4 in T6 and set up an email sender if needed (Requirements Q4 is due 2027-01-31). Create the volunteers' accounts before the session. | Kaden | A confirmation email fails or is delayed in T6 testing | T4, T6, T23 |
