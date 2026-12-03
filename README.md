<!-- ═══════════════════════════════ HERO ═══════════════════════════════ -->
<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,45:1f6feb,100:8957e5&height=230&section=header&text=Aaditya%20Uniyal&fontSize=62&fontColor=ffffff&fontAlignY=36&desc=AI%20Engineer%20%E2%80%A2%20Distributed%20Backends%20%E2%80%A2%20Multi-Cloud&descSize=18&descAlignY=58&animation=fadeIn" width="100%" alt="Aaditya Uniyal" />
</p>

<p align="center">
  <a href="https://github.com/AadityaUniyal">
    <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=700&size=22&duration=2800&pause=800&color=58A6FF&center=true&vCenter=true&width=760&lines=I+build+agentic+LLM+systems+that+do+real+work;RAG+%E2%80%A2+Vector+Search+%E2%80%A2+Multi-Agent+Pipelines;Event-driven+backends%3A+FastAPI+%2B+RabbitMQ+%2B+Redis;Certified+across+Oracle+%E2%80%A2+Microsoft+%E2%80%A2+Google+Cloud;GDG+on+Campus+GEU+Lead+%E2%80%9827" alt="Typing SVG" />
  </a>
</p>

<p align="center">
  <a href="https://aadityauniyal.vercel.app"><img src="https://img.shields.io/badge/Portfolio-aadityauniyal.vercel.app-000000?style=for-the-badge&logo=vercel&logoColor=white" alt="Portfolio" /></a>
  <a href="https://www.linkedin.com/in/aaditya-uniyal-48ab7b342/"><img src="https://img.shields.io/badge/LinkedIn-2.9K%2B_followers-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="mailto:aaditya.uniyal22@gmail.com"><img src="https://img.shields.io/badge/Email-Say_hi-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Internships-2-1f6feb?style=flat-square&labelColor=0d1117" alt="Internships" />
  <img src="https://img.shields.io/badge/Certifications_%26_Badges-10%2B-8957e5?style=flat-square&labelColor=0d1117" alt="Certifications" />
  <img src="https://img.shields.io/badge/Goldman_Sachs_Hackathon-Top_19%25-6F9CDE?style=flat-square&labelColor=0d1117" alt="Goldman Sachs" />
  <img src="https://img.shields.io/badge/LeetCode-500%2B_solved-FFA116?style=flat-square&logo=leetcode&logoColor=white&labelColor=0d1117" alt="LeetCode" />
  <img src="https://komarev.com/ghpvc/?username=AadityaUniyal&style=flat-square&color=238636&label=Profile+views" alt="Profile views" />
</p>

---

## ⚡ About Me

```python
class AadityaUniyal:
    role       = "AI Engineer · Backend & Distributed Systems"
    education  = "B.Tech CSE @ Graphic Era University, Dehradun ('28)"
    builds     = ["Agentic LLM pipelines", "RAG & semantic search", "Event-driven backends"]
    clouds     = ["AWS", "Azure", "Google Cloud", "Oracle Cloud"]
    community  = ["GDG on Campus GEU — Lead", "AWS Student Builder Group GEU"]
    shipping   = "Quorum — distributed document intelligence with multi-agent auditing"

    def philosophy(self):
        return "Ship systems, not demos: async, observable, and verified by tests."
```

- 🤖 **AI that does real work** — I've shipped multi-agent LLM pipelines in production at an internship, with auditor agents that check what the model extracts.
- ⚙️ **Backends that stay fast** — queues, background workers, caching, and streaming instead of blocking requests.
- ☁️ **Multi-cloud** — certified on Oracle, Microsoft Azure and Google Cloud, and building on AWS with the campus Builder Group.
- 🎤 **Community builder** — I lead GDG on Campus GEU and run workshops and events for student developers.

---

## 🏗️ How I Build — *Quorum architecture*

> A look inside my flagship project. Long-running work never blocks the API; low-confidence AI output goes to a human.

```mermaid
flowchart LR
    U([👤 User]) -->|upload PDF| FE[Next.js UI]
    FE -->|REST| API[FastAPI]
    API -->|publish job| MQ[(RabbitMQ)]
    MQ --> W1[OCR Worker]
    MQ --> W2[Extraction Worker]
    W2 --> AUD{Multi-Agent<br/>Consensus Audit}
    AUD -->|confident| PG[(PostgreSQL)]
    AUD -->|low confidence| HR[🧑‍⚖️ Human Review]
    HR --> PG
    W1 --> VEC[(ChromaDB<br/>vectors)]
    API <-->|cache| RD[(Redis)]
    FE -->|ask a question| API
    API -->|retrieve| VEC
    API -->|RAG answer · SSE stream| FE
```

---

## 💼 Experience

<table>
<tr>
<td width="72"><img src="https://img.shields.io/badge/AI-1f6feb?style=for-the-badge" alt="" /></td>
<td>

**Artificial Intelligence Intern** — *Cenlub Systems (ANSWRS)* · Summer 2026
- Co-built an **agentic, multi-agent LLM pipeline** (Python) that turns 50+ monthly engineering RFQ PDFs into structured Annexure-I sheets — **~70% less manual processing**.
- Built an **auditor agent** that validates extracted fields against engineering specs before storage — **~40% less manual verification**.

</td>
</tr>
<tr>
<td><img src="https://img.shields.io/badge/API-8957e5?style=for-the-badge" alt="" /></td>
<td>

**Backend AI Intern** — *FlyRank AI* · Jun – Aug 2026
- Backend AI engineering in Python.

</td>
</tr>
</table>

**Leadership & Community**

| Role | Organization | Period |
|---|---|---|
| 🟢 **Campus Organizer (Lead)** | Google Developer Groups on Campus — GEU | Oct 2026 – Present |
| 🟠 **Technical Associate** — cloud infrastructure & tech support | AWS Student Builder Group GEU | May 2026 – Present |
| 🔵 **Google Student Ambassador** | Google | Apr – Oct 2026 |
| 🟣 **Program Ambassador** | GirlScript Summer of Code (GSSoC) | Apr – Aug 2026 |
| 🍎 **Trainee** | iOS Development Centre, GEU | Current |

---

## 🚀 Featured Projects

<table>
<tr>
<td width="50%" valign="top">

### 🧾 [Quorum](https://github.com/AadityaUniyal/Quorum-)
**Distributed AI document intelligence.** Upload PDFs, review validated extractions, and query them with **semantic search + RAG**. OCR runs in **async RabbitMQ workers**, a **multi-agent consensus audit** flags weak extractions for human review, and answers **stream over SSE**.

![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![Next.js](https://img.shields.io/badge/Next.js-000?style=flat-square&logo=nextdotjs&logoColor=white)
![RabbitMQ](https://img.shields.io/badge/RabbitMQ-FF6600?style=flat-square&logo=rabbitmq&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-FF6F61?style=flat-square)

[🌐 Live demo](https://quorum-os.vercel.app) · [📂 Code](https://github.com/AadityaUniyal/Quorum-)

</td>
<td width="50%" valign="top">

### ☁️ [Mini-AWS (MiniCloud)](https://github.com/AadityaUniyal/Mini-AWS)
**A self-hosted AWS, built from scratch.** A team-built platform for compute, storage, database, networking and serverless. I owned **IAM** and **Lambda**: functions run in **isolated Docker containers**, trigger on S3 events, and failed instances **auto-recover**. Tests run in **GitHub Actions CI**.

![Java](https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white)
![Spring Boot](https://img.shields.io/badge/Spring_Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)

[📂 Code](https://github.com/AadityaUniyal/Mini-AWS)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🏪 [Darkstori](https://github.com/AadityaUniyal/Darkstori)
**Where should the next dark store go?** Ranks candidate locations from competitor presence, demographics, road distance and predicted demand. Benchmarked **XGBoost, Random Forest and Prophet** on 20+ features (85%+ accuracy on the project's test set), with **Redis caching** and background jobs.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-EB5E28?style=flat-square)

[🌐 Live demo](https://darkstori.vercel.app) · [📂 Code](https://github.com/AadityaUniyal/Darkstori)

</td>
<td width="50%" valign="top">

### 🛰️ [Nexus](https://github.com/AadityaUniyal/Nexus)
**A logistics command center.** Real-time **3D GIS**, deterministic what-if simulation, a voice copilot, and dual-engine AI (**Groq LLaMA 3.3** with **Gemini** failover).

![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB)
![Groq](https://img.shields.io/badge/Groq-F55036?style=flat-square)
![Gemini](https://img.shields.io/badge/Gemini-8E75B2?style=flat-square&logo=googlegemini&logoColor=white)

[🌐 Live demo](https://nexus-logistics-os.vercel.app/) · [📂 Code](https://github.com/AadityaUniyal/Nexus)

</td>
</tr>
</table>

<details>
<summary><b>➕ More things I've built</b></summary>
<br />

| Project | What it does | Stack |
|---|---|---|
| [Razor](https://github.com/AadityaUniyal/Razor) | Closed-loop revenue-recovery orchestrator for payment infrastructure | Python |
| [Fitness_Smarty](https://github.com/AadityaUniyal/Fitness_Smarty) | Meal analysis with Gemini + YOLOv8; LSTM weight-trend prediction | Python, CV, DL |
| [CamerTrack](https://github.com/AadityaUniyal/CamerTrack) | Real-time webcam dashboard with 13 toggleable CV modules | Python, Flask, OpenCV |
| [BarrierLens](https://github.com/AadityaUniyal/BarrierLens) | [Live demo](https://barrierlens-seven.vercel.app) | TypeScript |
| [LocalLens](https://github.com/AadityaUniyal/LocalLens) | Smart-city platform: traffic, blood-donor matching, complaints | JavaScript |
| [Customer-churn-predictor](https://github.com/AadityaUniyal/Customer-churn-predictor) | Churn prediction with XGBoost + SHAP explanations | Python, Streamlit |

</details>

---

## 🛠️ Tech Stack

<table>
<tr>
<td align="center" width="25%"><b>🔥 Core — what I ship with</b></td>
<td align="center"><img src="https://skillicons.dev/icons?i=python,java,fastapi,spring,nextjs,react,ts&theme=dark" alt="Core stack" /></td>
</tr>
<tr>
<td align="center"><b>🧱 Data & Infra</b></td>
<td align="center"><img src="https://skillicons.dev/icons?i=postgres,redis,mongodb,rabbitmq,docker,githubactions,linux&theme=dark" alt="Data and infrastructure" /></td>
</tr>
<tr>
<td align="center"><b>☁️ Cloud</b></td>
<td align="center"><img src="https://skillicons.dev/icons?i=aws,azure,gcp,vercel&theme=dark" alt="Cloud" />&nbsp;<img src="https://img.shields.io/badge/Oracle_Cloud-F80000?style=for-the-badge&logo=oracle&logoColor=white" height="48" alt="Oracle Cloud" /></td>
</tr>
<tr>
<td align="center"><b>🤖 AI / ML</b></td>
<td align="center">
<img src="https://img.shields.io/badge/Agentic_AI-8957e5?style=for-the-badge" alt="Agentic AI" />
<img src="https://img.shields.io/badge/Multi--Agent_LLMs-412991?style=for-the-badge" alt="Multi-agent LLMs" />
<img src="https://img.shields.io/badge/RAG-1f6feb?style=for-the-badge" alt="RAG" />
<img src="https://img.shields.io/badge/ChromaDB-FF6F61?style=for-the-badge" alt="ChromaDB" />
<img src="https://img.shields.io/badge/Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Gemini" />
<img src="https://img.shields.io/badge/XGBoost-EB5E28?style=for-the-badge" alt="XGBoost" />
<img src="https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="scikit-learn" />
<img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV" />
</td>
</tr>
<tr>
<td align="center"><b>🧰 Also fluent in</b></td>
<td align="center"><img src="https://skillicons.dev/icons?i=cpp,c,js,html,css,flask,maven,git,swift&theme=dark" alt="Also fluent in" /></td>
</tr>
</table>

---

## 🏅 Certifications

<table>
<tr><th align="left">☁️ Cloud & Architecture</th><th align="left">Issuer</th><th align="left">Verify</th></tr>
<tr><td>Oracle Database@AWS Certified Architect Professional</td><td><img src="https://img.shields.io/badge/Oracle-F80000?style=flat-square&logo=oracle&logoColor=white" alt="Oracle" /></td><td>—</td></tr>
<tr><td>Microsoft Certified: Azure Fundamentals</td><td><img src="https://img.shields.io/badge/Microsoft-0078D4?style=flat-square&logo=microsoftazure&logoColor=white" alt="Microsoft" /></td><td><a href="https://learn.microsoft.com/api/credentials/share/en-gb/AadityaUniyal-3073/903E2FCE3379445B">✔ credential</a></td></tr>
<tr><td>Google Cloud Computing Foundations Certificate</td><td><img src="https://img.shields.io/badge/Google_Cloud-4285F4?style=flat-square&logo=googlecloud&logoColor=white" alt="Google Cloud" /></td><td><a href="https://www.credly.com/badges/fb189a2b-4bc9-49e6-aea3-f6adf6ed87d9">✔ Credly</a></td></tr>
<tr><td>Google Cloud Skill Badges ×4 — Load Balancing on Compute Engine · Secure GCP Network · Data for ML APIs · App Dev Environment</td><td><img src="https://img.shields.io/badge/Google_Cloud-4285F4?style=flat-square&logo=googlecloud&logoColor=white" alt="Google Cloud" /></td><td><a href="https://www.credly.com/badges/b84c175e-572d-49d4-b8da-9e1c1d01e3a4">1</a> · <a href="https://www.credly.com/badges/1d9b47de-3976-4dba-a754-4008d76b700a">2</a> · <a href="https://www.credly.com/badges/7a886590-ea66-416a-a69d-1521e055d96c">3</a> · <a href="https://www.credly.com/badges/7565bb30-c473-4130-a8a2-384f223c5cfb">4</a></td></tr>
<tr><th align="left">🤖 AI & Data</th><th></th><th></th></tr>
<tr><td>Oracle AI Vector Search Certified Professional</td><td><img src="https://img.shields.io/badge/Oracle-F80000?style=flat-square&logo=oracle&logoColor=white" alt="Oracle" /></td><td>—</td></tr>
<tr><td>Oracle Certified Foundations Associate — Agentic AI</td><td><img src="https://img.shields.io/badge/Oracle-F80000?style=flat-square&logo=oracle&logoColor=white" alt="Oracle" /></td><td><a href="https://catalog-education.oracle.com/pls/certview/sharebadge?id=7BADACEE1DDA2AF7D2FE11DE342029F18D5EC9A5180BB5C90287E6118A17087E">✔ Oracle</a></td></tr>
<tr><td>Microsoft Certified: Fabric Data Engineer Associate</td><td><img src="https://img.shields.io/badge/Microsoft-0078D4?style=flat-square&logo=microsoft&logoColor=white" alt="Microsoft" /></td><td><a href="https://learn.microsoft.com/api/credentials/share/en-gb/AadityaUniyal-3073/D7EB7187CBD577BC?sharingId=CDE299CF58861963">✔ credential</a></td></tr>
<tr><td>Microsoft AI Skills Fest 2026</td><td><img src="https://img.shields.io/badge/Microsoft-0078D4?style=flat-square&logo=microsoft&logoColor=white" alt="Microsoft" /></td><td><a href="https://www.credly.com/badges/fc2d18b5-d05b-4eec-b2b8-b2d26f519041">✔ Credly</a></td></tr>
<tr><th align="left">🌟 Programs</th><th></th><th></th></tr>
<tr><td>McKinsey.org Forward Program 2026</td><td><img src="https://img.shields.io/badge/McKinsey_%26_Company-051C2C?style=flat-square" alt="McKinsey" /></td><td><a href="https://www.credly.com/badges/33a34568-91c5-4f83-a862-8040214c2b56">✔ Credly</a></td></tr>
</table>

## 🏆 Achievements

- 🥇 **Goldman Sachs Engineering Hackathon 2026** — top **19%** of **15,593** participants
- 💡 **500+** Data Structures & Algorithms problems solved on LeetCode
- 🌟 Selected for **McKinsey & Company's** *Forward* program 2026
- 🎤 Leading **GDG on Campus GEU** (2026–27) — workshops, study jams and events for student developers

---

## 📊 GitHub Analytics

<p align="center">
  <img width="98%" src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=AadityaUniyal&theme=tokyonight" alt="Contribution profile" />
</p>

<p align="center">
  <img width="49%" src="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=AadityaUniyal&theme=tokyonight" alt="GitHub stats" />
  <img width="49%" src="https://streak-stats.demolab.com?user=AadityaUniyal&theme=tokyonight&hide_border=true&background=1a1b27&date_format=M%20j%5B%2C%20Y%5D" alt="GitHub streak" />
</p>

<p align="center">
  <img width="49%" src="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=AadityaUniyal&theme=tokyonight" alt="Repos per language" />
  <img width="49%" src="https://github-profile-summary-cards.vercel.app/api/cards/most-commit-language?username=AadityaUniyal&theme=tokyonight" alt="Most commit language" />
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/AadityaUniyal/AadityaUniyal/output/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/AadityaUniyal/AadityaUniyal/output/github-contribution-grid-snake.svg" />
    <img alt="Contribution snake" src="https://raw.githubusercontent.com/AadityaUniyal/AadityaUniyal/output/github-contribution-grid-snake-dark.svg" />
  </picture>
</p>

---

<p align="center">
  <b>Building something with LLMs, distributed systems or the cloud? Let's talk.</b><br />
  <a href="https://www.linkedin.com/in/aaditya-uniyal-48ab7b342/">LinkedIn</a> · <a href="mailto:aaditya.uniyal22@gmail.com">Email</a> · <a href="https://aadityauniyal.vercel.app">Portfolio</a>
</p>

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:8957e5,55:1f6feb,100:0d1117&height=120&section=footer" width="100%" alt="footer" />
</p>
