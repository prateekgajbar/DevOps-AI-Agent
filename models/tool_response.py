from pydantic import BaseModel

class ToolResponse(BaseModel):
    tool: str
    command: str