from pydantic import BaseModel, Field

class ConfigSchema(BaseModel):
    seed: int = Field(..., ge=0)
    window: int = Field(..., gt=0)
    version: str