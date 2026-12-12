# Campus Companion

**Final Design Report** · CS5001 Senior Design, Fall 2026 · University of Cincinnati

A schedule-aware campus companion app for first-year and transfer students, starting with UC's Uptown West campus. This README is the team's design report: every design document is linked from it.

## Table of Contents

1. [Team Names and Project Abstract](#1-team-names-and-project-abstract)
2. [Project Description](#2-project-description)
3. [User Stories and Design Diagrams](#3-user-stories-and-design-diagrams)
4. [Project Tasks and Timeline](#4-project-tasks-and-timeline)
5. [ABET Concerns Essay](#5-abet-concerns-essay)
6. [PPT Slideshow](#6-ppt-slideshow)
7. [Self-Assessment Essays](#7-self-assessment-essays)
8. [Professional Biographies](#8-professional-biographies)
9. [Budget](#9-budget)
10. [Appendix](#10-appendix)

---

## 1. Team Names and Project Abstract

| Name | Major | Role |
| --- | --- | --- |
| Kaden Sawyer | Computer Science | Backend: the server (C1 to C7, G1 to G4), the data model, and deployment |
| Laila Raines | Computer Science | Frontend: the A1 mobile app; test lead |

**Faculty advisor:** Professor Yu Zhao, CEAS, Department of Computer Science

**Abstract**

Campus Companion is a mobile app that helps first-year and transfer students at the University of Cincinnati get to class on time and find campus events. Students upload a schedule PDF and pick interests; the app maps the walk between back-to-back classes and suggests events that fit their free time. Verified club heads post events, and interested students get a notice within 60 seconds.

---

## 2. Project Description

**Goal:** Help first-year and transfer students at the University of Cincinnati get to class on time and find campus events that fit their schedule and interests.

The app takes a student's class schedule as its foundation and builds everything else around it:

- **Schedule import:** the student uploads their class schedule as a PDF, reviews the courses the app reads from it, and saves them. Manual entry is the fallback.
- **Routes between classes:** each walk between back-to-back classes is drawn on a campus map, with its time, its distance, and whether the gap is tight.
- **Event suggestions:** campus events in the student's interest categories that fit between classes, after the real walk from the previous class and to the next one.
- **Club events and notices:** an admin verifies each club head against GetInvolvedUC, UC's student organization site. Verified club heads post and cancel events, and students with a matching interest get a push notice within 60 seconds.

### Who it's for

- **Primary:** first-year and transfer students who don't know campus yet.
- **Secondary:** heads of student clubs who want to reach interested students.
- **Hidden:** students who use a screen reader, and the university's student-records privacy office (FERPA).

### The core problem

Ranking and routing: given a student's classes, the walks between buildings, and their interests, work out which events they can actually reach and are worth recommending.

### Scope

This release covers the features above for the 62 buildings of Uptown West. The orientation flow, study spaces, and dining from our first idea, and professor ratings from the Week 4 draft, are out of scope for this release. The full Won't list is in the [Requirements Document](Requirements_Document.md), section 7.

### Tech stack

| Layer | Choice |
| --- | --- |
| Mobile | React Native, built with Expo development builds |
| Web | React with Vite (the A2 admin portal is a stretch goal) |
| Server | Python and FastAPI |
| Database | Supabase (PostgreSQL) |
| Auth | Supabase Auth, UC email addresses only |
| Maps | OpenStreetMap data, drawn with MapLibre on OpenFreeMap tiles |
| Notifications | Expo Push Service |

The [Technical Specification](Technical_Specification.md) gives the reason for each choice.

### Privacy

Class schedules are student record data and likely fall under FERPA. The app:

- asks for explicit consent before storing a schedule,
- stores only the minimum data it needs,
- never shares a student's schedule or location with another user unless that
  student opts in, and
- fully deletes data when a student deletes it.

The [Ethics Statement](Ethics_Statement.md) covers privacy, security, licensing, and our use of AI tools.

### Status

- [x] Project idea approved
- [x] Repository set up with CI and branch protection
- [x] Faculty advisor confirmed (2026-10-22)
- [x] User stories and use cases
- [x] D0, D1, and D2 designs
- [x] Requirements Document, Technical Specification, and Test Plan
- [x] Project plan for the spring semester
- [x] Fall Design Presentation (2026-11-25)
- [ ] App folders scaffolded (development starts 2026-12-14)

---

## 3. User Stories and Design Diagrams

### 3.1 User stories

Full stories, use cases, and acceptance criteria: [User_Stories.md](User_Stories.md) ([PDF](User_Stories.pdf)).

| ID | Stakeholder | Story |
| --- | --- | --- |
| US-01 | First-year or transfer student | Load my class schedule without typing in every course, so I can see where I need to be each day. |
| US-02 | First-year or transfer student | See campus events that don't conflict with my classes, so I can take part in events that interest me and meet people. |
| US-03 | Head of a student club | Post and cancel my club's events, so interested students hear about changes within a minute without me messaging each one. |
| US-04 | Student who uses a screen reader | Have every part of my schedule and event information read out completely and in order, so I can find my classes and events on my own. |
| US-05 | First-year or transfer student | Know how long it takes to walk between back-to-back classes, so I arrive on time. D2 added US-05-M: each walk is drawn on a map. |

### 3.2 Design diagrams

Every diagram's source is in [`docs/Design_Diagrams/`](docs/Design_Diagrams/) as a draw.io file.

**D0: High-level design** ([D0_High_Level_Design.md](docs/Design_Diagrams/D0_High_Level_Design.md), [PDF](docs/Design_Diagrams/D0_High_Level_Design.pdf))

![D0 block diagram](docs/Design_Diagrams/D0_Block_Diagram.png)

D0 splits the system into seven components in two pipelines that meet at the event data: students go through C1 → C2 → C3, and clubs go through C4 → C5 → C6 → C7. D0 also has a [data-flow diagram](docs/Design_Diagrams/D0_Data_Flow_Diagram.png). We keep D0 unchanged so it can be compared with D1 and D2. Its components still hold, but D2 Part 2.15 revised its interfaces, and the Week 8 plan replaced its proposed owners. Where they differ, D2 and the Technical Specification are current.

**D1: Detailed design** ([D1_Detailed_Design.md](docs/Design_Diagrams/D1_Detailed_Design.md))

![D1 data model](docs/Design_Diagrams/D1_Data_Model.png)

D1 details the data model and the two algorithms that break the product if they are slow or wrong: C2's walk table between all 62 buildings and C3's event fit check. It also gives the build-versus-reuse decisions, the API contract, and the technology choices. Its other figure is the [D1 detailed system](docs/Design_Diagrams/D1_Detailed_System.png).

**D2: Complete design** ([D2_Detailed_Design.md](docs/Design_Diagrams/D2_Detailed_Design.md))

![D2 complete system](docs/Design_Diagrams/D2_Complete_System.png)

D2 finishes every component, adds the glue components G1 to G4 and the apps, and records edge cases, traceability, and design rationale. Its other figures are the [data model additions](docs/Design_Diagrams/D2_Data_Model.png), the [event posting flow with error paths](docs/Design_Diagrams/D2_Error_Paths.png), and the [state machines](docs/Design_Diagrams/D2_State_Machines.png).

### 3.3 Conventions

Every figure has its own legend, and all use UC Red, black, and white with Tahoma text. Each document's conventions table gives the full rules: [D0 Part 1](docs/Design_Diagrams/D0_High_Level_Design.md), [D1 Part 1](docs/Design_Diagrams/D1_Detailed_Design.md), and [D2 Part 1](docs/Design_Diagrams/D2_Detailed_Design.md).

- **Red rounded boxes** are components we build (C1 to C7). **White rounded boxes with a red outline** are glue components we build (G1 to G4).
- **Dashed shapes** are external systems and services we reuse (E1 to E3, Supabase, Expo). The **white square box** is the apps (A1, A2), and figures are people.
- **Arrows** show the direction data moves, and a double arrow is a request and its response. Labels such as I3 are interface IDs from D0 Part 4, revised in D2 Part 2.15.
- **Data models:** each red-header table is a PostgreSQL table, and the dashed table belongs to Supabase Auth. PK marks a primary key and FK a foreign key. Crow's foot cardinality is shown at both ends of every line.
- **Flows and state machines:** diamonds are decisions. Red arrows and boxes with a thick red outline are error paths and failure states.

### 3.4 Components and their purpose

Owners follow the Week 8 plan: Kaden builds the server and Laila builds the mobile app.

| ID | Component | Purpose | Owner |
| --- | --- | --- | --- |
| C1 | Information Check | Reads a schedule PDF into course drafts, saves courses only after the student confirms, and stores consent and interests. | Kaden |
| C2 | Route Planner | Imports map data ahead of time, stores the walk between every pair of buildings, and returns each leg's walk time, distance, status, and path. | Kaden |
| C3 | Event Check | Suggests events in the student's categories that fit between classes after the real walk plus a 5-minute margin. | Kaden |
| C4 | Club Check | Handles club verification requests, admin approval, and revocation, and takes the club head's post and cancel requests. | Kaden |
| C5 | Club Categories | Holds GetInvolvedUC's 23 categories and limits each event to its club's categories. | Kaden |
| C6 | Event Classifier | Checks, saves, lists, and cancels events, and writes a notice job in the same transaction. | Kaden |
| C7 | Interest Finder | A worker that claims notice jobs, finds students with a matching interest, and counts them for the club head. | Kaden |
| G1 | Authentication | Checks the login token, the confirmed UC email, consent, and the admin role on every request. | Kaden |
| G2 | Notifications | Registers phones' push tokens and sends notices through Expo, with retries. | Kaden |
| G3 | Configuration | Loads and checks the settings and secrets at startup. | Kaden |
| G4 | Logging | Writes one JSON line per request or job, with no personal data. | Kaden |
| A1 | Mobile app | The main product: sign-up, consent, schedule import, the route map, event lists, club head screens, and notices. | Laila |
| A2 | Web app and admin portal | Admin pages for club requests. A stretch goal (T25); until it exists, admins use the server's /docs page. | Kaden |
| E1 | Open Map Data | OpenStreetMap buildings and paths for Uptown West, imported ahead of time. | External |
| E2 | Campus Links | GetInvolvedUC, UC's student organization site, which an admin checks each club against. | External |
| E3 | OpenFreeMap | Background map tiles under each walk. | External |
| | Supabase, Expo Push Service | The database and login service, and the push notice relay. | Reused |

### 3.5 Requirements, specification, and test plan

| Document | Version | What it holds |
| --- | --- | --- |
| [Requirements Document](Requirements_Document.md) ([PDF](Requirements_Document.pdf)) | 1.2, 2026-12-01 | REQ-01 to REQ-20, NFR-01 to NFR-12, and CON-01 to CON-05, with MoSCoW priorities |
| [Technical Specification](Technical_Specification.md) ([PDF](Technical_Specification.pdf)) | 1.3, 2026-12-11 | Architecture, interfaces, all 24 endpoints, the database schema, and the stack |
| [Test Plan](Test_Plan.md) ([PDF](Test_Plan.pdf)) | 1.2, 2026-12-11 | TC-001 to TC-079: 69 cases for the 23 Must requirements and one for each Should, Could, and CON-03 row; metrics M-01 to M-15; and the test schedule |

Professor Zhao approved the Requirements Document and the Technical Specification (version 1.1) on 2026-11-18.

### 3.6 Traceability matrix

Each row maps a requirement to the design element that meets it and to the test cases that check it. The full matrix, with section references into D1 and D2, is in the [Technical Specification](Technical_Specification.md), section 6. Every row has at least one test case, and all 79 test cases trace back to a row: 69 cover the 23 Must requirements, and TC-070 to TC-079 cover the Should and Could requirements and CON-03. The other constraints are tested through the requirements that carry them.

| ID | Requirement | Priority | Design element | Test cases |
| --- | --- | --- | --- | --- |
| REQ-01 | Accept only PDFs of 10 MB or less | Must | C1 upload guard, I1a; A1 size check | TC-001 to TC-003 |
| REQ-02 | Show 5 courses within 10 s | Must | C1 parse_schedule(), match_building() | TC-004 to TC-006 |
| REQ-03 | Review, confirm in 5 s, or cancel | Must | C1 PUT /v1/schedule/courses, replace_courses; A1 import flow | TC-007 to TC-009 |
| REQ-04 | No courses or unreadable: manual entry in 10 s | Must | C1 import_schedule() error paths | TC-010 to TC-012 |
| REQ-05 | Building suggestions in 2 s | Should | C1 GET /v1/buildings; building table | TC-070 |
| REQ-06 | Save nothing before consent | Must | C1 and G1: consented_at, require_consent | TC-013 to TC-015 |
| REQ-07 | Save 0 to 20 interest categories | Must | C1 PUT /v1/me/interests; C5 category list | TC-016 to TC-018 |
| REQ-08 | Walk time and status for each leg | Must | C2 build_walk_table(), get_walk(), GET /v1/schedule/routes | TC-019 to TC-021 |
| REQ-09 | Draw each walk on a map | Should | C2 walk_time.path; A1 route map; E3 | TC-071 |
| REQ-10 | Suggest events that fit between classes | Must | C3 suggest_events(); C6 list_candidate_events() | TC-022 to TC-024 |
| REQ-11 | List published events with a category filter | Must | C6 GET /v1/events | TC-025 to TC-027 |
| REQ-12 | Request, approve, or deny a club | Must | C4 club_request, decide_club_request; E2 check | TC-028 to TC-030 |
| REQ-13 | Revoke a club and cancel its events | Could | C4 revoke endpoint; cancel_club_events | TC-072 |
| REQ-14 | Limit event categories to the club's | Should | C5 resolve_event_categories(), club_category | TC-073 |
| REQ-15 | Post an event, listed in 5 s | Must | C6 save_event(), publish_event; C4 posting endpoint | TC-031 to TC-033 |
| REQ-16 | Reject a missing field, send 0 notices | Must | C6 save_event() errors | TC-034 to TC-036 |
| REQ-17 | Notice within 60 s, with retries | Must | C7 notification_job, process_job(); G2 send_push() | TC-037 to TC-039 |
| REQ-18 | Cancel and send a cancel notice in 60 s | Must | C6 cancel_event; C7 cancel jobs | TC-040 to TC-042 |
| REQ-19 | Show the interested count before cancelling | Should | C7 count_interested(); C4 club events endpoint | TC-074 |
| REQ-20 | Register and remove push tokens | Must | G2 push_device, POST and DELETE /v1/devices | TC-043 to TC-045 |
| NFR-01 | Withdrawing consent deletes courses and interests | Must | C1 DELETE /v1/me/consent | TC-046 to TC-048 |
| NFR-02 | Store and send the minimum | Must | G4 allow-list; G2 messages; A1 stores no schedule; C7 job cleanup | TC-049 to TC-051 |
| NFR-03 | Account deletion removes everything | Must | C1 DELETE /v1/me, delete_account_data, cascades | TC-052 to TC-054 |
| NFR-04 | Data isolation and secrets | Must | G1; G3; row-level security | TC-055 to TC-057 |
| NFR-05 | Open map data only, with credit | Must | E1 and C2 import_map(); E3 | TC-058 to TC-060 |
| NFR-06 | All 23 categories, filterable | Should | C5 category list; C6 category filter | TC-075 |
| NFR-07 | Free tiers, except a host up to $7 a month | Must | Whole system: build versus reuse (D2 2.16) | TC-061 to TC-063 |
| NFR-08 | Suggestions within 2 s | Should | C3 suggest_events() | TC-076 |
| NFR-09 | Only confirmed UC emails | Must | G1 current_user(); G3 ALLOWED_EMAIL_DOMAINS; app sign-up check | TC-064 to TC-066 |
| NFR-10 | Accessibility for every field | Must | A1 accessibility rules | TC-067 to TC-069 |
| NFR-11 | No partial writes | Should | C1, C4, C6, C7: PostgreSQL functions through rpc() | TC-077 |
| NFR-12 | No lost notice jobs after a restart | Should | C7 claim_notification_jobs lease | TC-078 |
| CON-01 | FERPA consent | Constraint | C1 and G1 (REQ-06, NFR-01) | TC-013 to TC-015, TC-046 to TC-048 |
| CON-02 | Open map source | Constraint | E1, C2, E3 (NFR-05) | TC-058 to TC-060 |
| CON-03 | Low consent friction | Constraint | A1 single consent screen in the first-run flow | TC-079 |
| CON-04 | Filter by identity-based groups | Constraint | C5; C6 filter (REQ-07, REQ-11) | TC-016 to TC-018, TC-025 to TC-027 |
| CON-05 | Events next to the schedule | Constraint | C3 and the A1 "For you" screen (REQ-10) | TC-022 to TC-024 |

---

## 4. Project Tasks and Timeline

- [Tasklist.md](Tasklist.md): the 25 tasks, T1 to T24 committed and T25 (the A2 admin portal) as a stretch goal, each with an owner.
- [Project Plan](Planning/Project_Plan.md) ([PDF](Planning/Project_Plan.pdf)): the milestones, Table 1 (timeline), Table 2 (effort matrix), the work breakdown structure, and the risk register.

**Division of work (decided 2026-11-19):** Kaden builds the server: C1 to C7, G1 to G4, the data model, and deployment. Laila builds the A1 mobile app, which is the main product, and leads testing.

**Schedule:** development starts on 2026-12-14, over winter break, at 6 hours a week each, then 10 hours a week each in the spring semester. The committed tasks need 93.6 hours from Kaden and 95.5 from Laila (109.5 and 111.7 with a 17% buffer), against 124 hours each.

| Milestone | Date | What it shows |
| --- | --- | --- |
| IM-01 | 2026-12-27 | Server and app skeletons run |
| IM-02 | 2027-01-17 | Foundation, sign-in, and consent working |
| IM-03 | 2027-01-31 | Schedule PDF import and walk table working |
| IM-04 | 2027-02-14 | Schedule saved and walks returned on staging over HTTPS |
| IM-05 (major) | 2027-02-28, demo 2027-03-03 | Mid-project demo to the advisor |
| IM-06 | 2027-03-14 | Server complete |
| IM-07 | 2027-03-28 | Mobile app feature complete and accessible |
| IM-08 (major) | 2027-04-11 | Feature freeze with all Must tests passing |
| IM-09 (major) | 2027-04-13 | Showcase |

---

## 5. ABET Concerns Essay

Full essay: [Constraints Essay](docs/Constraints_Essay.md) ([PDF](docs/Constraints_Essay.pdf)).

The essay covers three areas, and each became a constraint in the Requirements Document:

- **Legal:** the app stores class schedules, so it follows FERPA's consent principles and asks before saving anything (CON-01). It uses open map data instead of copyrighted school maps or logos (CON-02). Consent screens add friction at sign-up, so the consent step stays short (CON-03).
- **Diversity and cultural:** students arrive from very different backgrounds, so the event feed filters by interest and identity-based organizations instead of showing only the most popular events (CON-04).
- **Social:** putting events next to a student's schedule lowers the barrier to taking part, which helps new students make friends and connections (CON-05).

The [Ethics Statement](Ethics_Statement.md) covers the related professional concerns: privacy, security, licensing and attribution ([NOTICE.md](docs/NOTICE.md)), and our use of AI tools.

---

## 6. PPT Slideshow

We gave the Fall Design Presentation on 2026-11-25.

- [Final deck](Presentation/Presentation_Final.pptx)
- [Draft deck](Presentation/Presentation_Draft.pptx), reviewed with Professor Zhao on 2026-11-18
- [Presentation recording](Presentation/Campus_Companion_Video.mp4)
- [Advisor feedback on the draft](Presentation/Advisor_Feedback.md)

The slides are: (1) title, goal, and purpose; (2) contacts; (3) abstract; (4) user stories; (5) design diagram; (6) project constraints; (7) progress so far; (8) expected accomplishments; (9) expected Expo demo; (10) questions.

---

## 7. Self-Assessment Essays

| Member | Essay |
| --- | --- |
| Kaden Sawyer | [Add or link Kaden's self-assessment essay] |
| Laila Raines | [Add or link Laila's self-assessment essay] |

---

## 8. Professional Biographies

**Kaden Sawyer** ([full biography](docs/Professional_Biography.md))

Computer Science student at the University of Cincinnati, graduating in Spring 2027, focused on full-stack and mobile development with React Native and Next.js. Director of Digital Technology for ADVANCE at UC, and builder of Fund-It, a mobile and web app that pools donations for a weekly community-voted charity, built with React Native, Expo, Next.js, Supabase, and PostgreSQL.

**Laila Raines**

[Add Laila's professional biography, or a summary with a link to it]

---

## 9. Budget

**Expenses to date:** [$0. Confirm that the project has paid for nothing so far.]

| Item | Source | Value | Notes |
| --- | --- | --- | --- |
| Supabase, Expo, OpenStreetMap, OpenFreeMap, GitHub, and all libraries | Free plans and open-source licenses | $0 | NFR-07 allows only free tiers or services already paid for |
| Apple Developer Program membership | [Whose membership it is] | $99 a year | Already held before the project and used for iPhone push notices. [Confirm it is not charged to the project.] |
| Server host | Not chosen yet (Q1) | Up to $7 a month (planned) | Starts at deployment (T11), so no cost so far |

**Donated items:** [None. Or list each item with its value and who donated it.]

---

## 10. Appendix

### 10.1 References

- Libraries, datasets, and map assets, with their licenses: [NOTICE.md](docs/NOTICE.md)
- OpenStreetMap contributors, map data under the ODbL 1.0 (E1)
- GetInvolvedUC, UC's student organization site, for the 23 interest categories (E2)
- OpenFreeMap, background map tiles: https://openfreemap.org (E3)
- Supabase pricing: https://supabase.com/pricing (D1 Part 6)
- Azure for Students: https://azure.microsoft.com/en-us/free/students (D1 Part 6)
- Railway pricing: https://www.activepieces.com/blog/railway-pricing-2026-plans-usage-rates-and-costs (D1 Part 6)
- Render pricing: https://actualdatabase.com/render-free-vs-starter-pricing/ (D1 Part 6)
- Expo push notifications: https://docs.expo.dev/push-notifications/sending-notifications/ and https://docs.expo.dev/push-notifications/faq/ (D2 2.11)

### 10.2 Repository links

Repository: https://github.com/kadeisnextUp/Capstone

| Document | Link |
| --- | --- |
| Team contract | [Team_Contract.md](docs/Team_Contract.md) ([PDF](docs/Team_Contract.pdf)) |
| User stories and use cases | [User_Stories.md](User_Stories.md) ([PDF](User_Stories.pdf)) |
| Constraints essay | [Constraints_Essay.md](docs/Constraints_Essay.md) ([PDF](docs/Constraints_Essay.pdf)) |
| D0, D1, and D2 designs | [docs/Design_Diagrams/](docs/Design_Diagrams/) |
| Requirements Document | [Requirements_Document.md](Requirements_Document.md) ([PDF](Requirements_Document.pdf)) |
| Technical Specification | [Technical_Specification.md](Technical_Specification.md) ([PDF](Technical_Specification.pdf)) |
| Test Plan | [Test_Plan.md](Test_Plan.md) ([PDF](Test_Plan.pdf)) |
| Task list and project plan | [Tasklist.md](Tasklist.md), [Project_Plan.md](Planning/Project_Plan.md) ([PDF](Planning/Project_Plan.pdf)) |
| Ethics statement and attribution | [Ethics_Statement.md](Ethics_Statement.md) ([PDF](Ethics_Statement.pdf)), [NOTICE.md](docs/NOTICE.md) |
| Presentation | [Presentation/](Presentation/) |
| Peer reviews of other teams' presentations | [Peer_Review_Notes.md](docs/Design_Diagrams/Peer_Review_Notes.md) |
| Professional biography | [Professional_Biography.md](docs/Professional_Biography.md) |
| Design notebooks | [notebooks/](notebooks/) |

**Repository structure.** The app folders are created when development starts:

```
/mobile     React Native app (planned)
/web        Web application and admin portal (planned)
/server     Backend API shared by both clients (planned)
/docs       Design diagrams, essays, and the team contract
/Planning   Project plan
/Presentation  Fall Design Presentation files
/notebooks  Design notebooks
```

**Contributing.**

- `main` must always be demoable. Don't commit to it directly.
- Branch off `main` with a prefix: `feat/`, `fix/`, or `chore/`. Keep each branch to one concern and merge it within a few days.
- Every change goes through a pull request and needs one approval.
- CI runs lint and tests for each folder on every PR (`mobile.yml`, `web.yml`, `server.yml` in `.github/workflows/`).

### 10.3 Meeting notes

Taken from Laila's design notebook ([raines_notebook.md](notebooks/raines_notebook.md)), which records our team and advisor meetings. The 2026-11-18 advisor meeting has its own record in [Advisor_Feedback.md](Presentation/Advisor_Feedback.md).

| Date | Meeting | Topics and decisions |
| --- | --- | --- |
| 2026-09-16 | Partner selection | Formed the team and agreed to brainstorm broadly. |
| 2026-09-23 | Team | Brainstormed and shortlisted six project ideas. |
| 2026-09-30 | Team | Chose the first-year and transfer student app; contacted two potential advisors; Assignments 2 and 3. |
| 2026-10-05 | Team | Began Assignment 4; widened the advisor search. |
| 2026-10-22 | Advisor, Zoom | Professor Zhao agreed to advise. Set a weekly Wednesday 2:30 meeting; planned to ask first-year and transfer students for input. |
| 2026-10-28 | Advisor, in person | Discussed Assignment 5 and possible implementations; reviewed the user stories; agreed to research similar apps. |
| 2026-10-28 | Team | Finished the team contract; added Professor Zhao to the CS Design Team spreadsheet. |
| 2026-11-04 | Team | Discussed dividing the coding work and a club and event portal; reviewed similar apps such as UC Mobile. |
| 2026-11-11 | Team | Finished Assignments 6 and 7; continued Assignments 8 to 10; began Assignment 11. |
| 2026-11-18 | Advisor | Reviewed D0, D1, D2, and the presentation draft (feedback AF-01 to AF-04). Professor Zhao approved the Requirements Document and Technical Specification. |
| 2026-11-19 | Team | Practiced and recorded the presentation; dropped the idea of adding a language model to the project. |
| 2026-11-25 | Class and advisor | Gave the Fall Design Presentation; received Professor Zhao's advisor assessment. |

### 10.4 Evidence of effort

Each member's design notebook records their weekly work, decisions, hours, and blockers for Weeks 1 to 14. The commit history shows each member's work in the repository.

| Member | Design notebook | Hours, Weeks 1 to 14 | Commits |
| --- | --- | --- | --- |
| Kaden Sawyer | [sawyer_notebook.md](notebooks/sawyer_notebook.md) | [Total hours] | [GitHub commits](https://github.com/kadeisnextUp/Capstone/commits?author=kadeisnextUp) |
| Laila Raines | [raines_notebook.md](notebooks/raines_notebook.md) | [Total hours] | [GitHub commits](https://github.com/kadeisnextUp/Capstone/commits?author=21laraines) |
