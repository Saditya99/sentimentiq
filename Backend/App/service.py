import asyncio
from DB.connect import manager
from DB.query import insert_database, save_reviews, update_status
from model.model import predict_reviews


async def process_reviews(name: str, texts: list[str], classifier):
    async with manager.get_conn() as conn:
        dataset_id = await insert_database(name, conn)
        await update_status(dataset_id, "processing", conn)

    try:
        reviews = await asyncio.to_thread(predict_reviews, texts, classifier)

        async with manager.get_conn() as conn:
            await save_reviews(dataset_id, reviews, conn)
            await update_status(dataset_id, "completed", conn)

    except Exception as e:
        async with manager.get_conn() as conn:
            await update_status(dataset_id, "failed", conn, error_message=str(e))
        raise

    return dataset_id