import streamlit as st
import sys
import os

# Add root directory to path so we can import app modules directly
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# Load Gemini API key from Streamlit Cloud Secrets if available
if "GOOGLE_API_KEY" in st.secrets:
    os.environ["GOOGLE_API_KEY"] = st.secrets["GOOGLE_API_KEY"]

from app.agent_graph import ResearchOutreachAgent
from app.database import init_db, save_run, get_recent_runs

st.set_page_config(page_title="LangGraph Research Agent", layout="wide")
st.title("🤖 Autonomous Company Research & Outreach Agent")
st.caption("Powered by LangGraph Stateful Workflows, DuckDuckGo Search & Gemini")

@st.cache_resource
def load_agent():
    init_db()
    return ResearchOutreachAgent()

agent = load_agent()

col1, col2 = st.columns(2)
with col1:
    company = st.text_input("Target Company Name", value="Razorpay", placeholder="e.g., Razorpay, Zepto, Postman")
with col2:
    role = st.text_input("Target Decision Maker Role", value="Head of AI / Engineering")

if st.button("Run Agentic Workflow", type="primary") and company:
    with st.spinner(f"Agent researching {company}, verifying facts, and drafting outreach..."):
        result = agent.run(company, role)
        save_run(company, role, result["research_summary"], result["outreach_email"])

        st.success(f"Completed in {result['revision_count']} research & reflection iteration(s)!")

        left, right = st.columns(2)
        with left:
            st.subheader("📊 Verified Research Brief")
            st.markdown(result["research_summary"])
        with right:
            st.subheader("✉️ Personalized Outreach Draft")
            st.text_area("Copy-ready Email", value=result["outreach_email"], height=260)

st.divider()
st.subheader("🗂️ Recent Agent Runs (Database Log)")
runs = get_recent_runs(limit=5)
if runs:
    for item in runs:
        with st.expander(f"{item['company_name']} — {item['target_role']} ({item['created_at'][:10]})"):
            st.markdown("**Research Summary:**")
            st.markdown(item["research_summary"])
            st.markdown("**Outreach Email:**")
            st.code(item["outreach_email"])
else:
    st.info("No agent runs logged yet. Enter a company above and click 'Run Agentic Workflow'!")
