from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from api.database.session import get_db
from api.schemas.health import (
    HealthResponse,
    LivenessResponse,
    ReadinessResponse,
)

router = APIRouter(
    prefix="/health",
    tags=["Health"],
)


@router.get("/", response_model=HealthResponse)
async def health_check():
    return {
        "status": "healthy",
        "service": "agentic-data-engineering-platform",
    }


@router.get("/live", response_model=LivenessResponse)
async def liveness_check():
    return {
        "status": "alive",
    }


@router.get("/ready", response_model=ReadinessResponse)
async def readiness_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))

        return {
            "status": "ready",
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database connection unavailable",
        )