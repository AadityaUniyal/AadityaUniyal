<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
  <img src="assets/header-light.svg" alt="Aaditya Uniyal. I build AI agents and the backends they run on. Drawn as a git commit graph of projects and internships." width="1200">
</picture>

<p align="center">
  <a href="https://aadityauniyal.vercel.app">Portfolio</a> &nbsp; / &nbsp;
  <a href="https://www.linkedin.com/in/aaditya-uniyal-48ab7b342/">LinkedIn</a> &nbsp; / &nbsp;
  <a href="mailto:aaditya.uniyal22@gmail.com">Email</a>
</p>

## About me

I'm Aaditya, a Computer Science student at Graphic Era University in Dehradun. I build AI agents and the backend systems they depend on: APIs, queues, databases, and the plumbing that keeps long-running jobs from slowing everything else down.

This year I interned as an AI engineer at **Cenlub Systems**, where I helped build a multi-agent LLM pipeline that turns engineering RFQ PDFs into structured sheets, and as a backend AI engineer at **FlyRank AI**. On campus, I'm the **Lead of GDG on Campus GEU**, where we run workshops and events for student developers.

| Internships | Hackathons | Problem solving | Certified by |
| :--- | :--- | :--- | :--- |
| **2 AI engineering** internships in 2026 | **Top 19%** of 15,593 at the Goldman Sachs Engineering Hackathon | **500+** LeetCode problems solved | **Oracle, Microsoft** and **Google Cloud** |

## Selected work

### Quorum · checks documents so people don't have to

<a href="https://quorum-os.vercel.app"><img src="assets/quorum-dashboard.jpg" alt="Quorum dashboard: documents verified automatically, a review queue for the ones that need a person, and recent activity" width="100%"></a>

Quorum reads invoices and receipts, points every figure back to where it sits on the page, re-does the arithmetic, and only accepts the fields it can prove. Anything it can't stand behind goes to a human review queue. OCR and extraction run as background jobs on RabbitMQ workers so the API stays responsive, and you can search and ask questions across your documents with RAG over ChromaDB, with answers streamed live over SSE.

`FastAPI` · `Next.js` · `RabbitMQ` · `PostgreSQL` · `ChromaDB` · `Redis`

**[Try the live demo](https://quorum-os.vercel.app)** (no sign-up) · [Repository](https://github.com/AadityaUniyal/Quorum-)

### More projects

| Project | What it is | Built with |
| :--- | :--- | :--- |
| **[Mini&#8209;AWS](https://github.com/AadityaUniyal/Mini-AWS)** | A team-built, self-hosted AWS-style cloud. I built the **IAM** and **Lambda** modules: functions run in isolated Docker containers, fire on S3 events, and failed instances recover on their own. Tests for permissions, tenant isolation and failures run on GitHub Actions. | Java · Spring Boot · Docker · GitHub Actions |
| **[Darkstori](https://github.com/AadityaUniyal/Darkstori)** | Ranks where a delivery company should open its next dark store, using competitor presence, demographics, road distance and predicted demand. I compared XGBoost, Random Forest and Prophet on 20+ features; the chosen model reached 85%+ accuracy on the test data. | Python · FastAPI · PostgreSQL · Redis · XGBoost |
| **[Nexus](https://github.com/AadityaUniyal/Nexus)** | A logistics operations platform: a live map of fleets and depots, Monte Carlo simulation to predict delays and test reroutes, a separate dashboard for each role, and a no-install driver web app with QR proof of delivery. [Live demo](https://nexus-logistics-os.vercel.app/) | Next.js · FastAPI · PostgreSQL · Leaflet · Azure |

## Experience

| When | Role | What I did |
| :--- | :--- | :--- |
| Oct&nbsp;2026&nbsp;–&nbsp;now | **Lead · GDG on Campus GEU** | Lead the campus Google Developer Group and organize workshops and technical events. |
| Jun&#8288;–&#8288;Aug&nbsp;2026 | **Backend AI Intern · FlyRank AI** | Backend AI engineering in Python. |
| May&#8288;–&#8288;Aug&nbsp;2026 | **AI Engineering Intern · Cenlub Systems** | Co-built a multi-agent LLM pipeline that converts 50+ RFQ PDFs a month into Annexure-I sheets, cutting manual processing by about 70%. Built an auditor agent that checks extracted fields against specs before storage, cutting manual verification by about 40%. |

## Tools I work with

| Area | Technologies |
| :--- | :--- |
| **Languages** | <img height="34" src="https://skillicons.dev/icons?i=java,python,cpp,c,js,ts" alt="" /><br><sub>Java · Python · C++ · C · JavaScript · TypeScript · SQL</sub> |
| **Backend** | <img height="34" src="https://skillicons.dev/icons?i=fastapi,spring,flask,rabbitmq" alt="" /><br><sub>FastAPI · Spring Boot · Flask · RabbitMQ · REST · SSE</sub> |
| **AI & ML** | <img height="34" src="https://skillicons.dev/icons?i=sklearn,opencv" alt="" /><br><sub>LLM agents · RAG · semantic search · scikit-learn · XGBoost · OpenCV</sub> |
| **Data** | <img height="34" src="https://skillicons.dev/icons?i=postgres,mongodb,redis" alt="" /><br><sub>PostgreSQL · MongoDB · Redis · ChromaDB</sub> |
| **Cloud & DevOps** | <img height="34" src="https://skillicons.dev/icons?i=docker,githubactions,linux,aws,azure,gcp" alt="" /><br><sub>Docker · GitHub Actions · Linux · AWS · Azure · Google Cloud</sub> |
| **Frontend** | <img height="34" src="https://skillicons.dev/icons?i=react,nextjs" alt="" /><br><sub>React · Next.js</sub> |

## Certifications

- **Oracle Certified Foundations Associate, Agentic AI** · Oracle · Aug 2026 · [verify](https://catalog-education.oracle.com/pls/certview/sharebadge?id=7BADACEE1DDA2AF7D2FE11DE342029F18D5EC9A5180BB5C90287E6118A17087E)
- **Microsoft Certified: Fabric Data Engineer Associate** · Microsoft · Aug 2026 · [verify](https://learn.microsoft.com/api/credentials/share/en-gb/AadityaUniyal-3073/D7EB7187CBD577BC?sharingId=CDE299CF58861963)
- **Microsoft Certified: Azure Fundamentals** · Microsoft · Oct 2026 · [verify](https://learn.microsoft.com/api/credentials/share/en-gb/AadityaUniyal-3073/903E2FCE3379445B)
- **Google Cloud Computing Foundations** · Google Cloud · Aug 2026 · [verify](https://www.credly.com/badges/fb189a2b-4bc9-49e6-aea3-f6adf6ed87d9)

<details>
<summary>More credentials</summary>

- Oracle Database@AWS Certified Architect Professional · Oracle · 2026
- Oracle AI Vector Search Certified Professional · Oracle · 2026
- Google Cloud skill badges: [Load Balancing on Compute Engine](https://www.credly.com/badges/b84c175e-572d-49d4-b8da-9e1c1d01e3a4) · [Secure Google Cloud Network](https://www.credly.com/badges/1d9b47de-3976-4dba-a754-4008d76b700a) · [Prepare Data for ML APIs](https://www.credly.com/badges/7a886590-ea66-416a-a69d-1521e055d96c) · [App Dev Environment](https://www.credly.com/badges/7565bb30-c473-4130-a8a2-384f223c5cfb)
- [McKinsey.org Forward Program](https://www.credly.com/badges/33a34568-91c5-4f83-a862-8040214c2b56) · McKinsey & Company · Jun 2026
- [Microsoft AI Skills Fest](https://www.credly.com/badges/fc2d18b5-d05b-4eec-b2b8-b2d26f519041) · Microsoft · Jun 2026

</details>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/AadityaUniyal/AadityaUniyal/output/github-contribution-grid-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/AadityaUniyal/AadityaUniyal/output/github-contribution-grid-snake.svg" />
  <img alt="Contribution graph being eaten by a snake" src="https://raw.githubusercontent.com/AadityaUniyal/AadityaUniyal/output/github-contribution-grid-snake.svg" />
</picture>

---

**Hiring for backend or AI engineering?** I'd like to hear about it. [Email me](mailto:aaditya.uniyal22@gmail.com) or reach out on [LinkedIn](https://www.linkedin.com/in/aaditya-uniyal-48ab7b342/).
