# 🚀 Live Deployment & Visual Walkthrough (`DEMO.md`)

🔗 **Try the Live App:** [https://7kzcbsigcv3mflin9f36pc.streamlit.app/](https://7kzcbsigcv3mflin9f36pc.streamlit.app/)

This visual guide walks through deploying the **Autonomous Research & Outreach Agent** to Streamlit Community Cloud and running real-time multi-step agentic workflows.

---

## Step 1: Open Streamlit Community Cloud Workspace
Sign in with GitHub (`dinesh-916`) and click **Create app** to start a new cloud deployment.


<img width="955" height="479" alt="Screenshot 2026-11-27 224239" src="https://github.com/user-attachments/assets/7705f216-c89e-46f0-a340-317fc46524a4" />

---

## Step 2: Select Public GitHub Repository Deployment
Choose **Deploy a public app from GitHub** to connect the `autonomous-research-agent` repository for automated builds.


<img width="955" height="479" alt="Screenshot 2026-11-27 224239" src="https://github.com/user-attachments/assets/40445ed0-8f8c-4b39-9d46-e58a3541da57" />

---

## Step 3: Configure Repository, Main File & API Secrets
Select `Dinesh-916/autonomous-research-agent` (`main` branch), set the main file path to `frontend/streamlit_app.py`, add your `GOOGLE_API_KEY` inside **Advanced settings**, and click **Deploy**.

<img width="833" height="467" alt="Screenshot 2026-11-27 224344" src="https://github.com/user-attachments/assets/387d9f95-e0e2-4e6b-bebb-dbc0a12b64c5" />


---

## Step 4: Live Agentic Research & Outreach Generation
1. Enter a **Target Company Name** (e.g., `Razorpay`) and **Target Decision Maker Role** (e.g., `Head of AI / Engineering`).
2. Click **Run Agentic Workflow** to trigger the LangGraph pipeline (DuckDuckGo web search → Pydantic fact-check reflection → personalized email drafting) and log the output to the database.

<img width="959" height="509" alt="Screenshot 2026-11-27 225812" src="https://github.com/user-attachments/assets/5190fba6-5b4e-487d-9466-8ec65a42bfd2" />
<img width="959" height="507" alt="Screenshot 2026-11-28 000326" src="https://github.com/user-attachments/assets/b3b0ea9e-b60f-4e15-8613-efc08e2c6767" />
<img width="1908" height="1794" alt="screencapture-7kzcbsigcv3mflin9f36pc-streamlit-app-2026-11-28-00_07_15" src="https://github.com/user-attachments/assets/20aa7558-aafa-473c-95ae-029b6f515b06" />



