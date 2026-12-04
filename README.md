<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg" />
  <img src="assets/header-dark.svg" alt="Jaafar Rezk — Full-Stack Engineer: backend architecture, performance, product engineering" width="100%" />
</picture>

<br /><br />

[![Portfolio](https://img.shields.io/badge/Portfolio-0F9488?style=flat-square&logo=googlechrome&logoColor=white)](https://jaafar-rizk-portfolioite.base44.app/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/jaafar-rezk-software-engineer-full-stack-developer)
[![Email](https://img.shields.io/badge/Email-jaafarrezk98%40gmail.com-24292F?style=flat-square&logo=gmail&logoColor=white)](mailto:jaafarrezk98@gmail.com)
![Location](https://img.shields.io/badge/Location-Damascus%2C%20Syria-57606A?style=flat-square&logo=googlemaps&logoColor=white)

</div>

## About

I'm a full-stack engineer with **3+ years** of experience building production systems end to end, from API design and data modelling to the interfaces people use every day.

My focus is **backend architecture and performance**: clear service boundaries, deliberate data access, observable background jobs, and improvements measured against real baselines rather than guesses.

- 🔭 **Currently** building AI-assisted bilingual search at **MITEMAVERICK** and product platforms at **Codify**
- ⚙️ **Core stack** — NestJS · Laravel · Next.js · React · Redis · PostgreSQL / MongoDB
- 🎯 **Interested in** distributed systems, caching strategy, event-driven design, and developer experience
- 🤝 **Open to** new opportunities and collaboration

## Impact at a glance

<table>
  <tr>
    <td align="center" width="20%"><h3>~95%</h3><sub>search requests served from cache</sub></td>
    <td align="center" width="20%"><h3>−40%</h3><sub>API latency<br />480 → 290 ms</sub></td>
    <td align="center" width="20%"><h3>2.8×</h3><sub>job throughput<br />150 → 420 jobs/min</sub></td>
    <td align="center" width="20%"><h3>3×</h3><sub>faster deploys<br />18 → 6 min</sub></td>
    <td align="center" width="20%"><h3>25–45%</h3><sub>faster SQL on<br />1.2M+ row tables</sub></td>
  </tr>
</table>

## Featured work

<table>
  <tr>
    <td valign="top" width="50%">

### 🏥 Tababti — AI medical search

Bilingual (EN ↔ AR) medical search built on NestJS microservices and a Next.js App Router front end. Parallel multi-entity queries, SSR/SSG for SEO, and a three-tier cache that serves **~95%** of production traffic.

`NestJS` `Next.js` `Redis` `BullMQ` `MongoDB`

[**Doctors app ↗**](https://doctors.mitemavericksolutions.cloud) · [**Admin dashboard ↗**](https://admin-tababti.mitemavericksolutions.cloud)

</td>
    <td valign="top" width="50%">

### ✨ Luminous Solutions — business platform

End-to-end business platform with modular APIs, a service-oriented architecture, and optimized data pipelines, running in production.

`Laravel` `React` `Redis` `PostgreSQL`

[**Open platform ↗**](https://luminous-solutions.up.railway.app/)

</td>
  </tr>
</table>

<details>
<summary><strong>More projects</strong></summary>
<br />

| Project | What it does | Stack |
| :-- | :-- | :-- |
| **Gym community** | Web dashboards and mobile app for training programs, activity tracking, and real-time notifications | React, React Native, Laravel, Redis, WebSockets |
| **Multi-vendor commerce** | Modular storefront with vendor management, secure payments, and live updates | Laravel, React, Redis, MySQL |
| **Hotel booking** | Room management, real-time availability, and payment workflows | Laravel, React Native, PostgreSQL |
| **Medical consultation** | Appointment booking, notifications, and secure patient communication | Laravel, React, MySQL |

</details>

## Architecture spotlight — cache-first search

A pattern I designed and run in production. Each layer absorbs traffic before it reaches a slower, more expensive one; misses are queued so the AI service is never overwhelmed, and results are written back so the same miss doesn't happen twice.

```mermaid
flowchart LR
    R([Request]) --> L1["<b>L1 · In-memory LRU</b><br/>1–5 ms · zero network I/O"]
    L1 -- miss --> L2["<b>L2 · Redis</b><br/>10–50 ms · shared across nodes"]
    L2 -- miss --> Q[["BullMQ queue<br/>rate-limited"]]
    Q --> AI["<b>L3 · AI service</b><br/>200–800 ms"]
    AI -. write-back .-> L2
    L2 -. promote .-> L1
```

Supporting details: normalized cache keys, event-driven cache warm-up on boot so the first user never hits a cold cache, and parallel multi-entity queries routed by an orchestrator service.

## Experience

**Full-Stack Developer · MITEMAVERICK** <sub>— 2025 – present</sub>
- Architected a NestJS microservice back end with AI-assisted EN → AR transliteration and a three-tier cache serving ~95% of requests.
- Built a BullMQ processing pipeline that shields the AI service from traffic spikes.
- Delivered a Next.js App Router front end with SSR/SSG, bilingual search, and infinite scroll.

**Full-Stack Developer · Codify** <sub>— 2025 – present</sub>
- Cut API response time **480 → 290 ms** with a service/repository architecture, validated with JMeter.
- Scaled background processing **150 → 420 jobs/min** with Redis queue workers.
- Reduced CI/CD deployments **18 → 6 min** with GitHub Actions; sped up SQL on 1.2M+ row tables by **25–45%**.

**Full-Stack Developer · Ajwaa Tourism & Travel (KSA)** <sub>— Jul – Oct 2024</sub>
- Improved backend response time **620 → 480 ms** and cut database load **35%** with Redis caching.
- Contributed to booking-flow changes that lifted funnel conversion **11%** in six weeks.
- Hardened the API with OAuth2 + JWT.

**Back-End Developer · Ather Company** <sub>— Mar – Jun 2024</sub>
- Built Laravel REST APIs with real-time features over WebSockets and Pusher; improved schema design and indexing.

**Laravel Developer · Maizny Company** <sub>— Feb 2023 – Jan 2024</sub>
- Reduced API response time **25%** through query tuning and caching; implemented OAuth2 and secure token management.
- Took part in Agile sprints, CI/CD pipelines, and peer code review.

## Tech stack

<table>
  <tr>
    <td><strong>Backend</strong></td>
    <td><img src="https://skillicons.dev/icons?i=nestjs,nodejs,laravel,php,graphql&theme=dark" alt="NestJS, Node.js, Laravel, PHP, GraphQL" height="40" /></td>
  </tr>
  <tr>
    <td><strong>Frontend</strong></td>
    <td><img src="https://skillicons.dev/icons?i=react,nextjs,ts,js,tailwind,redux&theme=dark" alt="React, Next.js, TypeScript, JavaScript, Tailwind CSS, Redux" height="40" /></td>
  </tr>
  <tr>
    <td><strong>Data & messaging</strong></td>
    <td><img src="https://skillicons.dev/icons?i=postgres,mysql,mongodb,redis,kafka&theme=dark" alt="PostgreSQL, MySQL, MongoDB, Redis, Kafka" height="40" /> &nbsp;+ BullMQ</td>
  </tr>
  <tr>
    <td><strong>Infrastructure</strong></td>
    <td><img src="https://skillicons.dev/icons?i=docker,nginx,githubactions,jenkins,firebase&theme=dark" alt="Docker, Nginx, GitHub Actions, Jenkins, Firebase" height="40" /></td>
  </tr>
</table>

## Education & certifications

- 🎓 **Damascus University** — Information Technology, Software Engineering
  <br /><sub>Software system design, distributed systems, database optimization, compilers, networking</sub>
- 📜 **Agile Scrum Master** — Simplilearn <sub>(Nov 2025)</sub>
- 📜 **Business Analysis Basics** — Simplilearn <sub>(Nov 2025)</sub>

## GitHub activity

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api?username=JaafarRezk&show_icons=true&hide_border=true&count_private=true&include_all_commits=true&theme=github_dark&bg_color=0D1117" />
  <img src="https://github-readme-stats.vercel.app/api?username=JaafarRezk&show_icons=true&hide_border=true&count_private=true&include_all_commits=true" height="165" alt="GitHub statistics for JaafarRezk" />
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=JaafarRezk&layout=compact&hide_border=true&theme=github_dark&bg_color=0D1117" />
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=JaafarRezk&layout=compact&hide_border=true" height="165" alt="Most used languages" />
</picture>

</div>

---

<div align="center">

**Let's build something reliable together.**
<br />
[Portfolio](https://jaafar-rizk-portfolioite.base44.app/) · [LinkedIn](https://www.linkedin.com/in/jaafar-rezk-software-engineer-full-stack-developer) · [jaafarrezk98@gmail.com](mailto:jaafarrezk98@gmail.com)

</div>
