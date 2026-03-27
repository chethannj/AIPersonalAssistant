from pydantic import BaseModel
from typing import Dict


class AgentAction(BaseModel):
    thought: str
    action:str
    input: Dict