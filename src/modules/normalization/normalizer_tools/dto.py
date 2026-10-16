from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class Ingredient(BaseModel):
    item: str
    amount: Optional[str] = Field(default=None, alias="yield")
    unit: Optional[str] = None
    prep: Optional[str] = None


    model_config = ConfigDict(populate_by_name=True)


class RecipeItem(BaseModel):
    is_recipe: bool = True
    title: Optional[str] = None
    ingredients: list[Ingredient] = Field(default_factory=list)
    equipment: list[str] = Field(default_factory=list)
    instructions: list[str] = Field(default_factory=list)

    model_config = ConfigDict(populate_by_name=True)

class Recipe(BaseModel):
    recipe_source_platform: str
    recipe_source_platform_url: str
    recipe_source_language: str
    recipe: RecipeItem