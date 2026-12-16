<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
  <img src="./assets/hero-light.svg" alt="Akmal Muzakki Bakir, AI engineer. Now at Qlip. Studied Data Science at Telkom University, GPA 3.91 of 4.00, summa cum laude." width="100%">
</picture>

I build AI software and ship it to real users. Most of my recent work is agents: multi-agent systems on Mastra, LangChain and MCP, and a WhatsApp assistant that talks to clinic patients. I also pre-train and fine-tune language models, including TOBA, which I wrote from scratch in PyTorch.

I studied Data Science at Telkom University and graduated summa cum laude. I give talks and mentor people in AI and data science communities.

Read more at [akmalmzkki25.github.io](https://akmalmzkki25.github.io/), find me on [LinkedIn](https://www.linkedin.com/in/akmalmb/), or write to [akmalm2003@gmail.com](mailto:akmalm2003@gmail.com).

## Now

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/route-dark.svg">
  <img src="./assets/route-light.svg" alt="MahvaBridge route: WhatsApp chat, booking, consultation, prescription, invoice, payment, shipping. Mahva Agent answers on WhatsApp and hands clinical questions and medication requests to a doctor." width="100%">
</picture>

At Qlip I built **MahvaBridge**, one system that runs a whole clinic. Operations used to be split across WhatsApp, spreadsheets and Airtable; now every step from the first chat to the courier happens in one place, on live patient data.

- **Mahva Agent** runs on the clinic's WhatsApp lines, built on Mastra. It answers from a curated knowledge base and books consultations against doctor availability. Clinical questions and medication requests go to a doctor instead.
- **Ad spend tied to revenue.** Meta Ads data is followed through leads, first consultation, first purchase and repeat orders, so the team sees ROAS and acquisition cost per campaign.
- **An MCP server** gives outside AI agents access to clinic data under the same role-based rules as the web app.

## Where I have worked

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/work-dark.svg">
  <img src="./assets/work-light.svg" alt="Timeline from 2021 to 2026: Telkom University (2021 to 2025), Kalbe Nutritionals data engineer intern (2023), BRIN research assistant (2024 to 2025), Bangkit Academy cloud computing (2024), Astra International data intelligence (2025), BFI Technologies ML engineer (2025), BitHealth AI engineer (2025 to 2026), AICO full-stack AI engineer (2025 to 2026), Qlip full-stack AI native engineer (2026 to now)." width="100%">
</picture>

## Selected projects

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/fig-hope-dark.svg">
  <img align="right" width="400" src="./assets/fig-hope-light.svg" alt="HOPE Reporting agent flow: question, clarify when the request is unclear, write SQL, run on ClickHouse, report.">
</picture>

### HOPE Reporting

BitHealth, for Siloam Hospitals. An agent that answers data requests against HOPE, the hospital information system. It asks a clarifying question when the request is unclear, writes and runs SQL over the ClickHouse warehouse, and returns the report. Several agents share the work of reading the question and writing the SQL, with session memory across turns.

LangGraph, FastAPI, Typesense, Redis, Vue

<br clear="right">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/fig-toba-dark.svg">
  <img align="left" width="400" src="./assets/fig-toba-light.svg" alt="TOBA figure: the informal Indonesian sentence 'gue lagi gabut, mabar yuk' split into tokens, with arcs showing attention from the last token, drawn for illustration.">
</picture>

### TOBA

BFI Technologies. A Transformer language model I wrote from scratch in PyTorch and trained on Indonesian slang and informal conversation, the way people actually text. I built the dataset, the prompt schema and the training loop, and modified the architecture for colloquial Indonesian.

PyTorch

<br clear="left">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/fig-plankton-dark.svg">
  <img align="right" width="400" src="./assets/fig-plankton-light.svg" alt="PlanktoScan figure: drawn phytoplankton, one centric and one pennate diatom, each segmented with a mask and then classified.">
</picture>

### PlanktoScan

BRIN. Phytoplankton identification from microscope images of Belitung waters, in two stages: segment each cell, then classify it. I compared DeepLabV3+, U-Net and SegNet for segmentation, and ViT, Swin, BigTransfer, RegNet and ConvNeXt for classification, including a fused transformer model. Prepared for journal publication.

PyTorch, TensorFlow, FastAPI, Flask

<br clear="right">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/fig-signify-dark.svg">
  <img align="left" width="400" src="./assets/fig-signify-light.svg" alt="Signify figure: the 21 hand landmarks MediaPipe finds in each camera frame, and the path from landmarks to a CNN classifier, autocorrect and text.">
</picture>

### Signify

Bangkit Academy. Real-time sign language recognition on Android. MediaPipe finds the hand, a CNN reads the sign, and autocorrect fixes the sentence. It also teaches signing with videos and quizzes. Top 5 capstone out of 677 teams.

MediaPipe, TensorFlow, FastAPI, Express, Cloud Run

<br clear="left">

### Also built

- **SPLASHBot**, Astra International. A chatbot on Gemini 1.5 Pro and 2.0 for macroeconomic questions, answering from historical sales data down to the city level.
- **Mechalens**, AICO. Text and images into short-form images and video, with batch generation, seed control and QRIS payments, built on BytePlus ModelArk.
- **Saturnus**, AICO. An ads dashboard on the TikTok Business API with scheduled data pulls and AI daily summaries.
- **TreSense**, hackathon. An agent that drafts replies to comments on video platforms and maps who talks to whom.
- **Gas pipeline anomaly detection**, Telkom University. Seasonal decomposition and level-shift detection against LSTM and VAE-GAN models.

## Record

| Year | Result | Competition | Entrants |
| ---: | --- | --- | ---: |
| 2025 | 1st place | ML prediction on Kaggle, ADIIP | 900+ |
| 2025 | Top 5 | Capstone, Bangkit Academy 2024 H2 | 677 teams |
| 2025 | 1st outstanding student | Highest GPA in Data Science, Telkom University | |
| 2024 | Bronze medal | Data Mining, GEMASTIK 2024 | 1,000+ |
| 2024 | 2nd place | Data Slayer 2, machine learning | 250+ |
| 2024 | 3rd place | Data science paper competition, ACTION UNESA | 80+ |
| 2023 | Gold medal | Indonesian Science Competition, mathematics | 1,000+ |
| 2023 | Gold medal | Olimpiade Sains Pemuda, mathematics | 1,000+ |

I also speak and mentor: *Beyond the Model: Building Multimodal and Agentic AI* (2026), GEMASTIK preparation sessions at Telkom University and Veterantech (2025, 2026), the *Bikin AI Dari 0* workshop (2025), and Python for data science at Himikan Unpad (2024).

## Tools

**Languages:** Python, Go, TypeScript, JavaScript, Java, SQL  
**Models and agents:** PyTorch, TensorFlow, Transformers, LangChain, LangGraph, Mastra, MCP, vLLM, LiteLLM, Gemini, OpenAI, OpenRouter  
**Backend:** FastAPI, Go Fiber, NestJS, Express, Fastify, Flask, Spring Boot  
**Frontend:** Next.js, React, Vue, TanStack Start, Tailwind, shadcn/ui  
**Data:** PostgreSQL, ClickHouse, MongoDB, Redis, Typesense, Elasticsearch, Neo4j, ChromaDB, BigQuery, Airflow, Spark  
**Infrastructure:** Docker, Google Cloud, AWS, Alibaba Cloud, BytePlus, GitHub Actions

## Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/activity-dark.svg">
  <img src="./assets/activity-light.svg" alt="GitHub contributions per week over the last year, and the languages used in public repositories. Redrawn daily." width="100%">
</picture>

<sub>Want to build something with AI together, or need a speaker for a tech talk? Email me at [akmalm2003@gmail.com](mailto:akmalm2003@gmail.com). The plates on this page are drawn by [scripts in this repo](./scripts), set in Hanken Grotesk, Newsreader and IBM Plex Mono.</sub>
