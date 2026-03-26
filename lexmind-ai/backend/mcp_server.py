from mcp.server.fastmcp import FastMCP
from app.agents.orchestrator import orchestrator
import os

mcp = FastMCP("LexMind AI Agent Server")

@mcp.tool()
def analyze_legal_case(case_text: str) -> dict:
    """
    Run the LexMind AI Multi-Agent pipeline on a raw legal document.
    Rounds text through 3 specialized LLM agents (Issue Agent, Research Agent, Confidence Agent)
    to extract structured analytics including Verdicts, Precedents, and Laws.
    """
    
    # Initialize state for LangGraph Orchestrator
    initial_state = {
        "case_id": "mcp-request",
        "raw_text": case_text[:20000]
    }
    
    # Run the multi-agent graph
    result = orchestrator.invoke(initial_state)
    
    # Return formatted result explicitly
    return {
        "primary_issue": result.get("primary_issue", "Failed"),
        "final_judgment": result.get("final_judgment", "Failed"),
        "precedent_analysis": result.get("precedent_analysis", []),
        "sections_of_law": result.get("sections_of_law", []),
        "ai_confidence_score": result.get("ai_confidence_score", 0),
        "status": "completed"
    }

if __name__ == "__main__":
    mcp.run()
