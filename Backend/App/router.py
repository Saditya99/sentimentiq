from fastapi import APIRouter, HTTPException, Request
import asyncpg
from DB.connect import manager
from DB.query import get_stats
from App.service import process_reviews

router = APIRouter()


@router.get("/datasets/{dataset_id}/stats")
async def dataset_stats(dataset_id: int):
    try:
        async with manager.get_conn(transactional=False) as conn:
            exists = await conn.fetchval(
                "SELECT 1 FROM datasets WHERE id = $1", dataset_id
            )
            if not exists:
                raise HTTPException(status_code=404, detail="Dataset not found")

            rows = await get_stats(dataset_id, conn)

            return {
                "dataset_id": dataset_id,
                "stats": [dict(r) for r in rows],
            }

    except HTTPException:
        raise
    except asyncpg.PostgresError as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")


@router.post("/datasets")
async def create_dataset(request: Request, name: str, texts: list[str]):
    classifier = request.app.state.model
    try:
        dataset_id = await process_reviews(name, texts, classifier)
        return {"dataset_id": dataset_id, "status": "completed"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))