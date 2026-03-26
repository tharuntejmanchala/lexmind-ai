from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.storage.mongodb import db
from typing import List, Dict

try:
    from langchain_groq import ChatGroq
    from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
except ImportError:
    pass

router = APIRouter()

@router.get("/")
async def list_cases(limit: int = 20):
    cases = await db.cases.find().limit(limit).to_list(length=limit)
    for c in cases:
        c["_id"] = str(c["_id"])
    return cases

@router.get("/{case_id}")
async def get_case(case_id: str):
    case = await db.cases.find_one({"case_id": case_id})
    if not case:
        raise HTTPException(status_code=404, detail="Case not found")
    case["_id"] = str(case["_id"])
    return case

class ChatRequest(BaseModel):
    message: str
    history: List[Dict[str, str]] = []

@router.post("/{case_id}/chat")
async def chat_with_case(case_id: str, req: ChatRequest):
    case = await db.cases.find_one({"case_id": case_id})
    if not case:
        raise HTTPException(status_code=404, detail="Case not found")
        
    raw_text = case.get("raw_text", "")
    system_prompt = f"You are a helpful Legal AI Assistant analyzing a specific Indian court case. Use the text below to answer the user's queries concisely.\n\nCase Text:\n{raw_text[:15000]}"
    
    messages = [SystemMessage(content=system_prompt)]
    for msg in req.history:
        if msg["role"] == "user":
             messages.append(HumanMessage(content=msg["content"]))
        else:
             messages.append(AIMessage(content=msg["content"]))
             
    messages.append(HumanMessage(content=req.message))

    try:
        llm = ChatGroq(temperature=0.2, model_name="llama-3.3-70b-versatile")
        response = llm.invoke(messages)
        return {"reply": response.content}
    except Exception as e:
        return {"reply": f"API Error: {str(e)}. Make sure your GROQ_API_KEY is configured in the .env file!"}
