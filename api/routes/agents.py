from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from api.database.session import get_db
from api.models.agent import Agent
from api.schemas.agent import AgentCreate, AgentResponse

router = APIRouter(prefix="/agents", tags=["Agents"])


@router.post("/", response_model=AgentResponse, status_code=status.HTTP_201_CREATED)
def create_agent(
    agent_data: AgentCreate,
    db: Session = Depends(get_db),
):
    agent = Agent(
        name=agent_data.name,
        agent_type=agent_data.agent_type,
    )

    db.add(agent)
    db.commit()
    db.refresh(agent)

    return agentSatyajeetmishra20dec1997
 