from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class AgentCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    agent_type: str = Field(min_length=1, max_length=50)


class AgentUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    agent_type: str | None = Field(default=None, min_length=1, max_length=50)
    status: str | None = Field(default=None, max_length=20)


class AgentResponse(BaseModel):
    id: int
    name: str
    agent_type: str
    status: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)