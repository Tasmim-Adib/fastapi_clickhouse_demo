from typing import List, Optional

from clickhouse_connect.driver.asyncclient import AsyncClient
from fastapi import APIRouter, Depends, HTTPException, Query

from infrastructure.database.dependencies import get_clickhouse_db
from models.event import EventCreate, EventResponse, EventQuery
from services.event_service import EventService

router = APIRouter()


def get_event_service(db: AsyncClient = Depends(get_clickhouse_db)) -> EventService:
    return EventService(db)


@router.post("/events", response_model=EventResponse, status_code=201)
async def create_event(
        event: EventCreate,
        service: EventService = Depends(get_event_service)
):
    """
    Create a new event in ClickHouse
    """
    try:
        return await service.create_event(event)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create event: {str(e)}")


@router.get("/events", response_model=List[EventResponse])
async def get_events(
        user_id: Optional[str] = Query(None, description="Filter by user ID"),
        event_name: Optional[str] = Query(None, description="Filter by event name"),
        limit: int = Query(10, ge=1, le=100, description="Number of events to return"),
        service: EventService = Depends(get_event_service)
):
    """
    Get events from ClickHouse with optional filters
    """
    try:
        query = EventQuery(user_id=user_id, event_name=event_name, limit=limit)
        return await service.get_events(query)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch events: {str(e)}")
