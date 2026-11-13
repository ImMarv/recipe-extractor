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
        return self.model_dump_json()


class RecipeData(BaseModel):
    url: str
    description: str | None = None
    comments: str | None = None
    transcript: str | None = None

    def __json__(self):
        return self.model_dump_json()


class VideoMetadata(BaseModel):
    title: str = ""
    description: str = ""
    uploader: str = ""
    upload_date: str = ""


class VideoComment(BaseModel):
    author: str = ""
    text: str = ""
    like_count: int = 0

class VideoIntake(BaseModel):
    metadata: VideoMetadata
    comments: list[VideoComment] = Field(default_factory=list)
class PipelineResult(BaseModel):
    state: str
    recipe: RecipeItem | None = None