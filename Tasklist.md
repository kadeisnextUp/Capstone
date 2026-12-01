# Tasklist.md

**Project:** Campus Companion
**Team members:** Kaden Sawyer, Laila Raines

Kaden builds the server and Laila builds the mobile app (A1), which is the main product, and leads testing. The A2 web app and admin portal is a stretch goal (T25). Module names follow D0, D1, and D2.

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
