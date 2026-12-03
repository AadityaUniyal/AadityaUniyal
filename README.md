<p align="center">
  <img src="assets/hero.svg" width="100%" alt="Aaditya Uniyal — AI Engineer · Distributed Backends · Multi-Cloud" />
</p>

<p align="center">
  <a href="https://aadityauniyal.vercel.app"><img src="https://img.shields.io/badge/Portfolio-0d1117?style=for-the-badge&logo=vercel&logoColor=white" alt="Portfolio" /></a>
  <a href="https://www.linkedin.com/in/aaditya-uniyal-48ab7b342/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="mailto:aaditya.uniyal22@gmail.com"><img src="https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
</p>

I build **AI systems that hold up in production**: multi-agent LLM pipelines, RAG and semantic search, running on **event-driven backends** that stay fast under load. At **Cenlub Systems** I co-built an agentic pipeline that cut manual RFQ processing by **~70%**. I'm a B.Tech CSE student at Graphic Era University and lead **GDG on Campus GEU**.

<p align="center">
  <img src="assets/snapshot.svg" width="100%" alt="2 AI internships · 10+ verified certifications · Top 19% Goldman Sachs Hackathon · 500+ LeetCode" />
</p>

## Featured work

<p align="center">
  <a href="https://github.com/AadityaUniyal/Quorum-"><img src="assets/cards/quorum.svg" width="49%" alt="Quorum — distributed document intelligence" /></a>
  <a href="https://github.com/AadityaUniyal/Mini-AWS"><img src="assets/cards/mini-aws.svg" width="49%" alt="Mini-AWS — self-hosted AWS platform" /></a>
</p>
<p align="center">
  <a href="https://github.com/AadityaUniyal/Darkstori"><img src="assets/cards/darkstori.svg" width="49%" alt="Darkstori — dark-store location ranking" /></a>
  <a href="https://github.com/AadityaUniyal/Nexus"><img src="assets/cards/nexus.svg" width="49%" alt="Nexus — logistics and spatial intelligence" /></a>
</p>

<p align="center">
  <b>Try them live →</b>
  <a href="https://quorum-os.vercel.app">Quorum</a> ·
  <a href="https://darkstori.vercel.app">Darkstori</a> ·
  <a href="https://nexus-logistics-os.vercel.app/">Nexus</a>
</p>

<details>
<summary><b>🔍 Under the hood: how Quorum is built</b></summary>
<br />

Long-running work never blocks the API, and low-confidence AI output always reaches a human.

```mermaid
flowchart LR
    U([User]) -->|upload PDF| FE[Next.js UI]
    FE -->|REST| API[FastAPI]
    API -->|publish job| MQ[(RabbitMQ)]
    MQ --> W1[OCR worker]
    MQ --> W2[Extraction worker]
    W2 --> AUD{Multi-agent<br/>consensus audit}
    AUD -->|confident| PG[(PostgreSQL)]
    AUD -->|low confidence| HR[Human review]
    HR --> PG
    W1 --> VEC[(ChromaDB)]
    API <-->|cache| RD[(Redis)]
    API -->|retrieve| VEC
    API -->|RAG answer via SSE| FE
```

</details>

## Experience

<p align="center">
  <img src="assets/timeline.svg" width="100%" alt="Experience timeline 2026" />
</p>

**AI Engineering Intern, Cenlub Systems (ANSWRS):** what I shipped
- Co-built a **multi-agent LLM pipeline** that turns 50+ monthly engineering RFQ PDFs into structured Annexure-I sheets, cutting manual processing time by **~70%**.
- Built an **auditor agent** that checks extracted fields against engineering specs before they're stored, cutting manual verification by **~40%**.

## Tech I use

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,java,ts,fastapi,spring,nextjs,react,postgres,redis,mongodb,rabbitmq,docker,githubactions,aws,azure,gcp&perline=8&theme=dark" alt="Python, Java, TypeScript, FastAPI, Spring Boot, Next.js, React, PostgreSQL, Redis, MongoDB, RabbitMQ, Docker, GitHub Actions, AWS, Azure, Google Cloud" />
</p>
<p align="center">
  <img src="https://img.shields.io/badge/Agentic_AI-8957e5?style=flat-square" alt="Agentic AI" />
  <img src="https://img.shields.io/badge/Multi--agent_LLMs-412991?style=flat-square" alt="Multi-agent LLMs" />
  <img src="https://img.shields.io/badge/RAG-1f6feb?style=flat-square" alt="RAG" />
  <img src="https://img.shields.io/badge/Vector_search-ChromaDB-FF6F61?style=flat-square" alt="Vector search with ChromaDB" />
  <img src="https://img.shields.io/badge/XGBoost-EB5E28?style=flat-square" alt="XGBoost" />
  <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white" alt="OpenCV" />
  <img src="https://img.shields.io/badge/C++-00599C?style=flat-square&logo=cplusplus&logoColor=white" alt="C++" />
</p>

## Verified credentials

<p align="center">
  <a href="https://catalog-education.oracle.com/pls/certview/sharebadge?id=7BADACEE1DDA2AF7D2FE11DE342029F18D5EC9A5180BB5C90287E6118A17087E"><img src="https://img.shields.io/badge/Oracle-Agentic_AI_Foundations_Associate-C74634?style=for-the-badge&logo=oracle&logoColor=white&labelColor=0d1117" alt="Oracle Agentic AI Foundations Associate" /></a>
  <img src="https://img.shields.io/badge/Oracle-AI_Vector_Search_Professional-C74634?style=for-the-badge&logo=oracle&logoColor=white&labelColor=0d1117" alt="Oracle AI Vector Search Professional" />
  <img src="https://img.shields.io/badge/Oracle-Database%40AWS_Architect_Professional-C74634?style=for-the-badge&logo=oracle&logoColor=white&labelColor=0d1117" alt="Oracle Database@AWS Architect Professional" />
  <a href="https://learn.microsoft.com/api/credentials/share/en-gb/AadityaUniyal-3073/D7EB7187CBD577BC?sharingId=CDE299CF58861963"><img src="https://img.shields.io/badge/Microsoft-Fabric_Data_Engineer_Associate-0078D4?style=for-the-badge&logo=microsoft&logoColor=white&labelColor=0d1117" alt="Microsoft Fabric Data Engineer Associate" /></a>
  <a href="https://learn.microsoft.com/api/credentials/share/en-gb/AadityaUniyal-3073/903E2FCE3379445B"><img src="https://img.shields.io/badge/Microsoft-Azure_Fundamentals-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white&labelColor=0d1117" alt="Microsoft Azure Fundamentals" /></a>
  <a href="https://www.credly.com/badges/fb189a2b-4bc9-49e6-aea3-f6adf6ed87d9"><img src="https://img.shields.io/badge/Google_Cloud-Computing_Foundations_%2B_4_skill_badges-4285F4?style=for-the-badge&logo=googlecloud&logoColor=white&labelColor=0d1117" alt="Google Cloud Computing Foundations and 4 skill badges" /></a>
  <a href="https://www.credly.com/badges/33a34568-91c5-4f83-a862-8040214c2b56"><img src="https://img.shields.io/badge/McKinsey.org-Forward_Program_2026-051C2C?style=for-the-badge&labelColor=0d1117" alt="McKinsey.org Forward Program 2026" /></a>
</p>

## On GitHub

<p align="center">
  <img width="100%" src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=AadityaUniyal&theme=github_dark" alt="GitHub contribution summary" />
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/AadityaUniyal/AadityaUniyal/output/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/AadityaUniyal/AadityaUniyal/output/github-contribution-grid-snake.svg" />
    <img alt="Contribution snake" src="https://raw.githubusercontent.com/AadityaUniyal/AadityaUniyal/output/github-contribution-grid-snake-dark.svg" />
  </picture>
</p>

<p align="center">
  <sub>Building with LLMs, distributed systems or the cloud? <a href="https://www.linkedin.com/in/aaditya-uniyal-48ab7b342/">Let's talk</a>.</sub>
</p>
