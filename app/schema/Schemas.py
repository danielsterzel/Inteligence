
from pydantic import BaseModel, field_validator, ConfigDict
from pydantic.alias_generators import to_camel
from pydantic_core import PydanticCustomError


class ChunkPipelineInit(BaseModel):
    root_dir: str
    limit: int | None
    extensions: set[str]

    model_config = ConfigDict(
        alias_generator=to_camel
    )

    @classmethod
    @field_validator("extensions")
    def validate(cls, v: set[str]) -> set[str]:

        if {"exe", "dll"} in v:
            raise PydanticCustomError(
                "file_extensions_error", "library and executable files are not allowed!"
            )

        return v

class ChunkPipelineResponse(BaseModel):
    msg: str
    ok: bool


class SemanticSearchRequest(BaseModel):
    text: str

class SemanticSearchResult(BaseModel):
    content: str
    distance: float

class SemanticSearchResponse(BaseModel):

    chunks: list[SemanticSearchResult]
    tokens: int

class RAGRequest(BaseModel):
    text: str

class RAGResponse(BaseModel):
    answer: str