from dataclasses import dataclass
from modules.application.common.base_model import BaseModel

@dataclass
class Comment(BaseModel):
    task_id: str
    account_id: str
    content: str
