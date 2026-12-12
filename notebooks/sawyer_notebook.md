# Senior Design Notebook

**Project:** Campus Companion, an app that helps first-year and transfer students get acclimated to campus\
**Student:** Kaden Sawyer\
**Team:** Kaden Sawyer, Laila Raines\
**Advisor:** Professor Yu Zhao\
**Term:** Fall 2026, Weeks 1 to 14 (Week 1 is the week of Aug 31)

**Every entry below is reconstructed.** I wrote them on 2026-12-11 from the team's meeting log (kept by Laila Raines), the repository's commit history, and the dated decisions in our design documents. Meeting hours come from the team log.

---

## Week 1 (Aug 31 to Sep 6), reconstructed

- **Worked on:** Course start. No project work recorded.
- **Decisions:** None; no team or project yet.
- **Hours:** 0 h
- **Blockers:** No partner yet.

## Week 2 (Sep 7 to Sep 13), reconstructed

- **Worked on:** Looking for a partner and a project. No project work recorded.
- **Decisions:** None.
- **Hours:** 0 h
- **Blockers:** No partner yet.

## Week 3 (Sep 14 to Sep 20), reconstructed

- **Worked on:** Partner selection meeting with Laila (9/16). We talked about our interests and past work: my database and web development experience, and Laila's web development experience.
- **Decisions:** Formed a team of two. Neither of us had a strong topic preference, so we agreed to brainstorm broadly.
- **Hours:** 10 min of meetings + 3 h own work = 3 h
- **Blockers:** None.

## Week 4 (Sep 21 to Sep 27), reconstructed

- **Worked on:** Brainstormed six project ideas with Laila (9/23). Created the GitHub repository and committed my professional biography (Assignment 1) (9/23).
- **Decisions:** Shortlisted six ideas, including the app for first-year students.
- **Hours:** 0.5 h meetings + 2 h own work = 4.5 h
- **Blockers:** None.

## Week 5 (Sep 28 to Oct 4), reconstructed

- **Worked on:** Team session (9/30): chose the topic, emailed Professors Hawkins and Aurisano about advising, and finished Assignments 2 and 3. Restructured the repository, added the GitHub Actions workflows for mobile, web, and server, set up the .gitignore and branch protection, merged the Constraints Essay (9/30), and wrote the new README (10/1).
- **Decisions:** The first-year and transfer student app is our project. One repository with one folder per app, every change through a pull request with one approval.
- **Hours:** 2.0 h meetings + 3 h own work = 5 h
- **Blockers:** No advisor yet.

## Week 6 (Oct 5 to Oct 11), reconstructed

- **Worked on:** Team meeting (10/5): started Assignment 4. Drafted the first part of the user stories (10/7) and the use cases (10/11).
- **Decisions:** Widened the advisor search beyond our first two contacts.
- **Hours:** 1.0 h meetings + 2 h own work = 3 h
- **Blockers:** No reply yet from Professors Hawkins or Aurisano.

## Week 7 (Oct 12 to Oct 18), reconstructed

- **Worked on:** No team meeting. Catching up on assignments.
- **Decisions:** None.
- **Hours:** 4 h
- **Blockers:** Still no advisor.

## Week 8 (Oct 19 to Oct 25), reconstructed

- **Worked on:** Revised the user stories (10/21): added the student-records privacy office as a hidden stakeholder, replaced the professor ratings story with walking time between classes (US-05), and sharpened the other stories. Merged the Week 4 user stories and use cases (PR #5). Changed CI so each workflow runs only when its app folder changes (10/22, PR #6). Zoom meeting with Professor Zhao (10/22).
- **Decisions:** Cut professor ratings, which depended on an outside ratings source. Professor Zhao is our advisor. We meet him on Wednesdays at 2:30, on Zoom or at Digital Futures. We will ask first-year and transfer students for suggestions.
- **Hours:** 0.5 h meetings + 3 h own work = 3.5 h
- **Blockers:** Advisor search resolved. Student input still needed.

## Week 9 (Oct 26 to Nov 1), reconstructed

- **Worked on:** Advisor meeting in person (10/28): Assignment 5, possible implementations, and our user stories. Team meeting (10/28): finished the team contract and merged it (PR #7), and added Professor Zhao to the CS Design Team spreadsheet.
- **Decisions:** Research whether a similar app already exists before going further.
- **Hours:** 2.0 h meetings + 2 h own work = 2 h
- **Blockers:** Assignment 5 still to finish.

## Week 10 (Nov 2 to Nov 8), reconstructed

- **Worked on:** Team meeting (11/4): how to divide the coding work, a portal for clubs and events, and similar apps such as UC Mobile. Drew the D0 block diagram from my sketch and committed the D0 draft (11/5).
- **Decisions:** Tentative split, me on the student side and Laila on the club side. Supabase (PostgreSQL and Supabase Auth) for the database and sign-in, because we both know it. A Python and FastAPI server on its own host, React with Vite for the web app, and interests as categories only (11/5). Diagrams use UC Red, black, and white with Tahoma.
- **Hours:** 1.5 h meetings + 3 h own work = 4.5 h
- **Blockers:** Needed an open map source. The server host is undecided.

## Week 11 (Nov 9 to Nov 15), reconstructed

- **Worked on:** Divided the assignment work (11/10). Added E2 Campus Links and interface I12 to D0 (11/10). Team meeting (11/11). Finished D0 and its PDF (PR #9), then drafted D1 and D2 (11/11). Revised Laila's Ethics Statement draft (11/12). I used Claude to draft parts of D1 and most of D2, as the Ethics Statement's AI-use table records, and reviewed and adjusted the results.
- **Decisions:** I take Assignments 6 and 7, Laila takes 8 to 10. Sizing for D1 and D2: Uptown West's 62 buildings and about 200 events every two weeks. Push notices through Expo, sent by a worker from a notification_job table. Multi-row writes run as database functions. The 23 GetInvolvedUC categories. Walks drawn on a map with MapLibre and OpenFreeMap. Sign-up limited to UC email addresses. Students don't save events to their schedule.
- **Hours:** 2.0 h meetings + 2 h own work = 4 h
- **Blockers:** Several deadlines close together. The host is still open (Q1).

## Week 12 (Nov 16 to Nov 22), reconstructed

- **Worked on:** Built the presentation draft (11/17 to 11/19). Advisor meeting (11/18): went over D0, D1, D2, and the presentation draft. Team meeting (11/19): practiced and recorded the presentation. Finished the slides (11/21) and wrote my reviews of three other teams' presentations for Assignment 13 (11/21).
- **Decisions:** Professor Zhao approved the Requirements Document and Technical Specification (11/18). Dropped the idea of adding a language model, which didn't fit our timeline. Decided to add student interview responses to the presentation, following his feedback. New plan (11/19): I build all the server work and Laila builds the mobile app and leads testing; the web admin portal is a stretch goal; we each work 6 hours a week over winter break.
- **Hours:** 1 h 10 min of meetings + 2 h own work = 3 h
- **Blockers:** No way to fit a language model in our timeline (resolved by dropping it).

## Week 13 (Nov 23 to Nov 29), reconstructed

- **Worked on:** Final version of the slides (11/24). Fixed merge conflicts between our stacked branches and merged D1, D2, the presentation draft, the peer reviews, and the video (PRs #15 to #19, 11/24). Presented in class and received Professor Zhao's advisor assessment (11/25).
- **Decisions:** We start coding over winter break.
- **Hours:** 10 min of meetings + 1 h own work = 1 h
- **Blockers:** None.

## Week 14 (Nov 30 to Dec 6), reconstructed

- **Worked on:** Updated the task list and project plan (Assignment 8), the Requirements Document and Technical Specification (version 1.2), and the Test Plan (version 1.1), then merged them and removed duplicate files from main (PRs #20 to #22, 12/1). No team meeting.
- **Decisions:** GitHub secret scanning checks for leaked secrets. Test phones are iOS 17 or later and Android 13 or later. Confirmed Expo development builds, the requirement priorities with the 2-second suggestion budget, and that events are suggested rather than saved.
- **Hours:** 2 h
- **Blockers:** None.

## Exam week (Dec 7 to Dec 13), after Week 14

- **Worked on:** Assembled the final design report in the README, removed stale document copies, and added test cases TC-070 to TC-079 so every requirement has a test.

---

**Total hours:  h** (team and advisor meetings: 11.0 h)

## Summary

This semester I set up our repository, its CI workflows, and its pull request rules, and wrote the user stories and use cases with Laila. I then led the design work: the D0, D1, and D2 diagrams and documents, the technology choices (Supabase, FastAPI, React Native with Expo, and MapLibre), and the presentation deck. I also revised the Ethics Statement, the project plan, the Requirements Document, the Technical Specification, and the Test Plan, and assembled the final report. The hardest stretch was Weeks 5 to 8, when we had no advisor. Once Professor Zhao joined, weekly meetings kept us on track, and he approved our requirements on 11/18. The biggest open question is the server host, which must stay awake to meet our timing budgets. Over winter break I start building the server, beginning with its skeleton, settings, and logging (milestone IM-01, 2026-12-27).
