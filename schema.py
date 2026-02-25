from typing import Optional

from pydantic import BaseModel


class STask(BaseModel):
    name:str
    description: Optional[str] = None




class StaskAdd(STask):
    id:int





