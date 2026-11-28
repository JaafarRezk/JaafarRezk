<div align="center">

<img src="assets/profile-banner.svg" alt="Jaafar Rezk — Full-Stack Engineer" width="100%" />

<br />

**Full-Stack Engineer · Backend Systems · Product-minded**

I build dependable digital products, from thoughtful interfaces to resilient services.
My work focuses on backend architecture, performance, and turning complex requirements into clear user experiences.

[Portfolio](https://jaafar-rizk-portfolioite.base44.app/) ·
[LinkedIn](https://www.linkedin.com/in/jaafar-rezk-software-engineer-full-stack-developer) ·
[Email](mailto:jaafarrezk98@gmail.com) ·
[GitHub](https://github.com/JaafarRezk)

</div>

---

## Selected work

### Tababti · Medical search

An AI-powered, bilingual medical search experience built around a NestJS service architecture and a Next.js front end. Search combines parallel multi-entity queries with server rendering and a three-stage cache: in-memory LRU, Redis, then a queued AI service. The production system serves approximately 95% of requests from cache.

`NestJS` `Next.js` `Redis` `BullMQ` `MongoDB`

[Doctors app](https://doctors.mitemavericksolutions.cloud) ·
[Admin dashboard](https://admin-tababti.mitemavericksolutions.cloud)

### Luminous Solutions · Business platform

A production platform built with modular APIs, service-oriented architecture, and optimized data pipelines.

`Laravel` `React` `Redis` `PostgreSQL`

[Open platform](https://luminous-solutions.up.railway.app/)

### Other projects

| Product | What it does | Technologies |
| --- | --- | --- |
| Gym community | Activity tracking, dashboards, and real-time notifications | React, Laravel, Redis, WebSockets |
| Multi-vendor commerce | Modular shopping experience with payments and live updates | Laravel, React, Redis, MySQL |
| Hotel booking | Room management, availability, and payment workflows | Laravel, React Native, PostgreSQL |
| Medical consultation | Appointment booking and secure patient communications | Laravel, React, MySQL |

---

## Engineering impact

| Improvement | Result |
| --- | --- |
| API response time | **480 ms → 290 ms** through service and repository architecture |
| Background processing | **150 → 420 jobs/min** with Redis queue workers |
| CI/CD deployments | **18 min → 6 min** with GitHub Actions |
| SQL query performance | **25–45% faster** on large datasets through indexing and query planning |
| AI search cache | Approximately **95% of requests served from cache** |

## How I work

I care about systems that stay understandable as they grow: clear service boundaries, deliberate data access, observable background jobs, and performance improvements measured against real baselines.

One pattern I use in production is a cache-first search pipeline:

```text
Request
  ├─ In-memory LRU     1–5 ms       normalized keys, zero network I/O
  ├─ Redis             10–50 ms     shared cache across application nodes
  └─ Queued AI service  200–800 ms  rate-limited work with result write-back
```

Cache misses are queued through BullMQ to protect the AI service from traffic spikes; completed results are written back so subsequent requests can use the faster layers.

---

## Experience

<details>
<summary><strong>MITEMAVERICK · Full-Stack Developer</strong> — 2025–present</summary>

- Built an AI-assisted bilingual search platform with NestJS microservices and a Next.js App Router front end.
- Designed a three-tier cache and BullMQ processing pipeline for resilient, low-latency search.
- Implemented parallel multi-entity queries and event-driven cache warmup.

</details>

<details>
<summary><strong>Codify · Full-Stack Developer</strong> — 2025–present</summary>

- Improved API response times with service and repository architecture.
- Increased background-job throughput and shortened CI/CD deployment time.
- Tuned SQL queries on large tables through indexing and query planning.

</details>

<details>
<summary><strong>Ajwaa Tourism &amp; Travel · Full-Stack Developer</strong> — Jul–Oct 2024</summary>

- Improved backend response times and reduced database load with Redis caching.
- Contributed to booking-flow improvements, authentication, and API security.

</details>

<details>
<summary><strong>Ather Company · Back-End Developer</strong> — Mar–Jun 2024</summary>

- Developed Laravel APIs and integrated real-time features with WebSockets and Pusher.
- Improved database structure and indexing.

</details>

<details>
<summary><strong>Maizny Company · Laravel Developer</strong> — Feb 2023–Jan 2024</summary>

- Optimized API response times with query tuning and caching.
- Implemented OAuth2 authentication and contributed to delivery pipelines and code reviews.

</details>

---

## Toolkit

**Backend** · NestJS, Laravel, Node.js, PHP, GraphQL<br />
**Frontend** · React, Next.js, TypeScript, JavaScript, Tailwind CSS<br />
**Data & messaging** · PostgreSQL, MySQL, MongoDB, Redis, Kafka, BullMQ<br />
**Infrastructure** · Docker, Nginx, GitHub Actions, Jenkins

---

## GitHub

<div align="center">

<img src="https://github-readme-stats.vercel.app/api?username=JaafarRezk&amp;show_icons=true&amp;theme=transparent&amp;hide_border=true" height="160" alt="Jaafar's GitHub statistics" />
<img src="https://github-readme-stats.vercel.app/api/top-langs/?username=JaafarRezk&amp;layout=compact&amp;theme=transparent&amp;hide_border=true" height="160" alt="Most used languages" />

</div>

<div align="center">

Damascus, Syria · [Portfolio](https://jaafar-rizk-portfolioite.base44.app/) · [LinkedIn](https://www.linkedin.com/in/jaafar-rezk-software-engineer-full-stack-developer) · [Email](mailto:jaafarrezk98@gmail.com)

</div>
