from fastapi import FastAPI
from pydantic import BaseModel
from app.agent_graph import ResearchOutreachAgent
from app.database import init_db, save_run, get_recent_runs

app = FastAPI(title="Autonomous Research & Outreach Agent")
init_db()
agent = ResearchOutreachAgent()

class ResearchRequest(BaseModel):
    company_name: str
    target_role: str = "Head of AI / Engineering"

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/run-agent")
def run_agent(req: ResearchRequest):
    result = agent.run(req.company_name, req.target_role)
    save_run(
        req.company_name,
        req.target_role,
        result["research_summary"],
        result["outreach_email"]
    )
    return {
        "company_name": req.company_name,
        "target_role": req.target_role,
        "research_summary": result["research_summary"],
        "outreach_email": result["outreach_email"],
        "iterations": result["revision_count"]
    }

@app.get("/history")
def history():
    return {"runs": get_recent_runs()}

