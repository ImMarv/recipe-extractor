from pydantic import BaseModel
from typing import List, Optional

class Ingredient(BaseModel):
    item: str
    yield_amount: Optional[str] = None

class Recipe(BaseModel):
    title: str
    ingredients: List[Ingredient]
    equipment: List[str]
    instructions: List[str]