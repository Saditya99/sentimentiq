import asyncpg
import os
import dotenv
from contextlib import asynccontextmanager

dotenv.load_dotenv()


class Connection:
    def __init__(self):
        self.pool = None

    async def connect(self):
        self.pool = await asyncpg.create_pool(
            host="localhost",
            user="postgres",
            password=os.getenv("DBPassword"),
            port=5432,
            database="emotion",
            min_size=1,
            max_size=10,
        )
        return self

    @asynccontextmanager
    async def get_conn(self, transactional: bool = True):
        if self.pool is None:
            raise RuntimeError("Pool not initialized. Call `await manager.connect()` first.")
        async with self.pool.acquire() as con:
            if transactional:
                async with con.transaction():
                    yield con
            else:
                yield con

    async def close(self):
        if self.pool is not None:
            await self.pool.close()
            self.pool = None


manager = Connection()
