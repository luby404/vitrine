from pydantic import BaseModel

class LpResume(BaseModel):
    estudantes:int
    professores:int

