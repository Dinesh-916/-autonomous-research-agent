from typing import TypedDict
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.prompts import ChatPromptTemplate
from langgraph.graph import StateGraph, END
from pydantic import BaseModel, Field

load_dotenv()

class AgentState(TypedDict):
    company_name: str
    target_role: str
    search_results: str
    research_summary: str
    is_sufficient: bool
    revision_count: int
    outreach_email: str

class FactCheckGrade(BaseModel):
    is_sufficient: bool = Field(description="True if research contains concrete company details or news")
    feedback: str = Field(description="What is missing if insufficient")

def _extract_text(content) -> str:
    if isinstance(content, list):
        return "".join([block.get("text", "") for block in content if isinstance(block, dict)])
    return str(content)

class ResearchOutreachAgent:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0.2)
        self.search_tool = DuckDuckGoSearchRun()
        self.graph = self._build_graph()

    def research_node(self, state: AgentState):
        company = state["company_name"]
        rev = state.get("revision_count", 0)
        query = (
            f"{company} company products recent news AI technology"
            if rev == 0
            else f"{company} latest business announcements overview"
        )

        try:
            raw_results = self.search_tool.run(query)
        except Exception as e:
            raw_results = f"Search fallback for {company}: {str(e)}"

        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are a senior business analyst. Summarize the search results into 4 concise bullet points covering core products, recent news, and technology focus."),
            ("human", "Company: {company}\nSearch Data: {data}")
        ])
        response = (prompt | self.llm).invoke({"company": company, "data": raw_results})
        summary = _extract_text(response.content)

        return {
            "search_results": raw_results,
            "research_summary": summary,
            "revision_count": rev + 1
        }

    def fact_check_node(self, state: AgentState):
        checker = self.llm.with_structured_output(FactCheckGrade)
        prompt = ChatPromptTemplate.from_messages([
            ("system", "Verify if the research summary has specific, actionable facts about the company rather than generic filler."),
            ("human", "Company: {company}\nSummary:\n{summary}")
        ])
        grade = (prompt | checker).invoke({
            "company": state["company_name"],
            "summary": state["research_summary"]
        })
        return {"is_sufficient": grade.is_sufficient}

    def writer_node(self, state: AgentState):
        prompt = ChatPromptTemplate.from_messages([
            ("system", "Write a concise, personalized B2B outreach email (under 150 words) referencing specific facts from the research summary. Avoid buzzwords."),
            ("human", "Company: {company}\nTarget Role: {role}\nResearch Summary:\n{summary}")
        ])
        response = (prompt | self.llm).invoke({
            "company": state["company_name"],
            "role": state["target_role"],
            "summary": state["research_summary"]
        })
        email = _extract_text(response.content)
        return {"outreach_email": email}

    def should_continue(self, state: AgentState):
        if state["is_sufficient"] or state["revision_count"] >= 2:
            return "write"
        return "research"

    def _build_graph(self):
        workflow = StateGraph(AgentState)
        workflow.add_node("research", self.research_node)
        workflow.add_node("fact_check", self.fact_check_node)
        workflow.add_node("write", self.writer_node)

        workflow.set_entry_point("research")
        workflow.add_edge("research", "fact_check")
        workflow.add_conditional_edges(
            "fact_check",
            self.should_continue,
            {"research": "research", "write": "write"}
        )
        workflow.add_edge("write", END)
        return workflow.compile()

    def run(self, company_name: str, target_role: str):
        initial_state = {
            "company_name": company_name,
            "target_role": target_role,
            "search_results": "",
            "research_summary": "",
            "is_sufficient": False,
            "revision_count": 0,
            "outreach_email": ""
        }
        return self.graph.invoke(initial_state)
