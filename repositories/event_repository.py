from clickhouse_connect.driver.asyncclient import AsyncClient
from models.event import EventCreate, EventResponse
from typing import List
from datetime import datetime
import json


class EventRepository:
    def __init__(self, db: AsyncClient):
        self.db = db

    async def create_event(self, event: EventCreate) -> EventResponse:
        query = """
            INSERT INTO events (event_name, event_data, user_id, timestamp)
            VALUES ({event_name:String}, {event_data:String}, {user_id:String}, now())
        """

        await self.db.command(
            query,
            parameters={
                "event_name": event.event_name,
                "event_data": event.event_data,
                "user_id": event.user_id
            }
        )

        # Fetch the last inserted event
        result = await self.db.query(
            """
            SELECT id, event_name, event_data, user_id, timestamp, created_at
            FROM events
            WHERE user_id = {user_id:String}
            ORDER BY created_at DESC
            LIMIT 1
            """,
            parameters={"user_id": event.user_id}
        )

        row = result.first_row
        return EventResponse(
            id=str(row[0]),
            event_name=row[1],
            event_data=row[2],
            user_id=row[3],
            timestamp=row[4],
            created_at=row[5]
        )

    async def get_events(
            self,
            user_id: str = None,
            event_name: str = None,
            limit: int = 10
    ) -> List[EventResponse]:
        conditions = []
        parameters = {}

        if user_id:
            conditions.append("user_id = {user_id:String}")
            parameters["user_id"] = user_id

        if event_name:
            conditions.append("event_name = {event_name:String}")
            parameters["event_name"] = event_name

        where_clause = " AND ".join(conditions) if conditions else "1=1"

        query = f"""
            SELECT id, event_name, event_data, user_id, timestamp, created_at
            FROM events
            WHERE {where_clause}
            ORDER BY timestamp DESC
            LIMIT {{limit:UInt32}}
        """

        parameters["limit"] = limit

        result = await self.db.query(query, parameters=parameters)

        events = []
        for row in result.result_rows:
            events.append(EventResponse(
                id=str(row[0]),
                event_name=row[1],
                event_data=row[2],
                user_id=row[3],
                timestamp=row[4],
                created_at=row[5]
            ))

        return events