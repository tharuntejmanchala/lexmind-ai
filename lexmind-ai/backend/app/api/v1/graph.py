from fastapi import APIRouter
from app.storage.neo4j import neo4j_driver

router = APIRouter()

@router.get("/precedents/{case_id}")
async def get_precedents(case_id: str):
    """Get the precedent graph for a specific case."""
    async with neo4j_driver.session() as session:
        # Dummy cypher query
        result = await session.run("MATCH (c:Case {case_id: $case_id})-[r:CITES]->(p:Case) RETURN p", case_id=case_id)
        return {"case_id": case_id, "precedents": []}
