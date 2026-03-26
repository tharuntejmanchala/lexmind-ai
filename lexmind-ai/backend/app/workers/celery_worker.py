import os
from dotenv import load_dotenv
load_dotenv()
from celery import Celery
from app.document.parser import parse_pdf_from_bytes
from app.agents.orchestrator import orchestrator

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
celery_app = Celery("lexmind_worker", broker=REDIS_URL, backend=REDIS_URL)

@celery_app.task
def process_case_pdf(case_id: str, raw_text: str):
    """Background task to run the agentic pipeline."""
    from app.agents.orchestrator import orchestrator
    
    # Run langgraph pipeline
    initial_state = {"case_id": case_id, "raw_text": raw_text[:5000]} # Truncating for memory limits
    result = orchestrator.invoke(initial_state)
    
    # Save to MongoDB synchronously
    import pymongo
    client = pymongo.MongoClient(os.getenv("MONGODB_URI", "mongodb://localhost:27017"))
    db = client[os.getenv("MONGODB_DB_NAME", "lexmind")]
    
    structured = {
        "primary_issue": result.get("primary_issue", ""),
        "sections_of_law": result.get("sections_of_law", []),
        "precedent_analysis": result.get("precedent_analysis", []),
        "final_judgment": result.get("final_judgment", "")
    }
    
    db.cases.update_one(
        {"case_id": case_id},
        {"$set": {
            "status": "completed", 
            "structured": structured,
            "raw_text": raw_text[:25000]
        }}
    )
    
    return result
