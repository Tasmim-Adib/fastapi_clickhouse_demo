from clickhouse_connect.driver.asyncclient import AsyncClient

from infrastructure.database.clickhouse import get_client


async def get_clickhouse_db() -> AsyncClient:
    client = get_client()

    if client is None:
        raise RuntimeError(
            "ClickHouse client not initialized. "
            "Make sure the FastAPI lifespan is configured correctly."
        )
    return client
