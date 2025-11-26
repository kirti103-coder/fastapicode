from pydantic import BaseModel
from typing import Optional

class StudentNote(BaseModel):
    name: str
    class_name: Optional[str] = None
    subject: Optional[str] = None
    marks: Optional[int] = None
    grade: Optional[str] = None
    pass_fail: Optional[str] = None
    important: bool = False