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

### Quorum

A document intelligence platform. You upload PDFs, review what the system extracted, and ask questions about them. OCR and extraction run as background jobs on RabbitMQ workers, so the API stays responsive, and extractions the system isn't confident about go to a human reviewer. Answers come from RAG over ChromaDB and stream to the UI with Server-Sent Events.

`FastAPI` · `Next.js` · `RabbitMQ` · `PostgreSQL` · `ChromaDB` · `Redis`

[Live demo](https://quorum-os.vercel.app) · [Repository](https://github.com/AadityaUniyal/Quorum-)

### Mini-AWS

A team-built, AWS-style platform for compute, storage, databases, networking and serverless, written in Java and Spring Boot. I built the IAM and Lambda modules: functions run in isolated Docker containers, can be triggered by S3 events, and failed instances recover on their own. Unit and integration tests cover permissions, multi-tenant isolation and failures, and run on GitHub Actions.

`Java` · `Spring Boot` · `Docker` · `GitHub Actions`

[Repository](https://github.com/AadityaUniyal/Mini-AWS)

### Darkstori

A backend that ranks candidate dark-store locations for delivery companies using competitor presence, demographics, road distance and predicted demand. I compared XGBoost, Random Forest and Prophet on 20+ features, and the chosen demand model reached 85%+ accuracy on the project's test data. Redis caches repeated calculations and long jobs run in the background.

`Python` · `FastAPI` · `PostgreSQL` · `Redis` · `XGBoost`

[Live demo](https://darkstori.vercel.app) · [Repository](https://github.com/AadityaUniyal/Darkstori)

### Nexus

A logistics and spatial intelligence platform with a real-time 3D map, deterministic what-if simulation and a voice copilot. The AI layer uses Groq (LLaMA 3.3) with Gemini as a fallback.

`TypeScript` · `3D GIS` · `Groq` · `Gemini`

[Live demo](https://nexus-logistics-os.vercel.app/) · [Repository](https://github.com/AadityaUniyal/Nexus)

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
