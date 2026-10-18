from pydantic import BaseModel, ConfigDict, Field


class Ingredient(BaseModel):
    item: str
    amount: str | None = Field(default=None, alias="yield")
    unit: str | None = None
    prep: str | None = None

    model_config = ConfigDict(populate_by_name=True)


class RecipeItem(BaseModel):
    is_recipe: bool = True
    title: str | None = None
    ingredients: list[Ingredient] = Field(default_factory=list)
    equipment: list[str] = Field(default_factory=list)
    instructions: list[str] = Field(default_factory=list)

    model_config = ConfigDict(populate_by_name=True)

    def __json__(self):
        return self.model_dump()


class Recipe(BaseModel):
    recipe_source_platform: str
    recipe_source_platform_url: str
    recipe_source_language: str
    recipe: RecipeItem
