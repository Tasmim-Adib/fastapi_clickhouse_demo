from typing import Optional

import clickhouse_connect
from clickhouse_connect.driver.asyncclient import AsyncClient

from config.settings import settings

clickhouse_client: Optional[AsyncClient] = None


async def init_clickhouse():
    global clickhouse_client

    print(f"🔌 Connecting to ClickHouse at {settings.clickhouse_host}:{settings.clickhouse_port}")

    try:
        clickhouse_client = await clickhouse_connect.get_async_client(
            host=settings.clickhouse_host,
            port=settings.clickhouse_port,
            username=settings.clickhouse_user,
            password=settings.clickhouse_password,
            database=settings.clickhouse_database
        )

        # Create table if not exists
        await clickhouse_client.command("""
            CREATE TABLE IF NOT EXISTS events (
                id UUID DEFAULT generateUUIDv4(),
                event_name String,
                event_data String,
                user_id String,
                timestamp DateTime DEFAULT now(),
                created_at DateTime DEFAULT now()
            ) ENGINE = MergeTree()
            ORDER BY (timestamp, id)
        """)

        print("✅ ClickHouse client initialized successfully")
        print(f"✅ Client object: {clickhouse_client}")

    except Exception as e:
        print(f"❌ Failed to initialize ClickHouse: {e}")
        raise


async def close_clickhouse():
    global clickhouse_client
    if clickhouse_client:
        try:
            await clickhouse_client.close()
            print("✅ ClickHouse client closed successfully")
        except Exception as e:
            print(f"❌ Error closing ClickHouse: {e}")
        finally:
            clickhouse_client = None


def get_client() -> Optional[AsyncClient]:
    """Helper function to get the current client"""
    return clickhouse_client
