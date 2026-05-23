from pydantic import BaseModel
from typing import Dict, Any

class ChunkDocument(BaseModel):
    text: str
    metadata: Dict[str, Any]