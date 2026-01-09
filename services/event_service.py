from typing import List

from clickhouse_connect.driver.asyncclient import AsyncClient

from models.event import EventCreate, EventResponse, EventQuery
from repositories.event_repository import EventRepository


class EventService:
    def __init__(self, db: AsyncClient):
        self.repository = EventRepository(db)

    async def create_event(self, event: EventCreate) -> EventResponse:
        # Add any business logic here (validation, transformation, etc.)
        return await self.repository.create_event(event)

    async def get_events(self, query: EventQuery) -> List[EventResponse]:
        # Add any business logic here
        return await self.repository.get_events(
            user_id=query.user_id,
            event_name=query.event_name,
            limit=query.limit
        )
