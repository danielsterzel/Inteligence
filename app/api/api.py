from fastapi import APIRouter, Depends
from pydantic.v1 import PathNotExistsError
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.Session import get_db_session
from app.schema.ChunkPipelineSchema import ChunkPipelineInit, ChunkPipelineResponse
from typing import Annotated

from app.indexing.Pipeline import Pipeline

router = APIRouter(prefix="/pipeline")


@router.post("/init", response_model=ChunkPipelineResponse)
async def chunk_pipeline(
    request: ChunkPipelineInit, db: Annotated[AsyncSession, Depends(get_db_session)]
):
    print(request)
    print(request.model_dump())

    pipeline = Pipeline(extensions=request.extensions, limit=request.limit, root_dir=request.root_dir, db=db)


    try:
        await pipeline.invoke()
    except SQLAlchemyError as e:
        print(repr(e))
        msg = "Chunk save failed"
        return ChunkPipelineResponse(msg=msg, ok=False)

    except PathNotExistsError as e:
        msg = "Given Path does not exist"
        return ChunkPipelineResponse(msg=msg, ok=False)


    return ChunkPipelineResponse(msg="Pipeline invoked successfully", ok=True)

