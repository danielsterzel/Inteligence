from fastapi import APIRouter, Depends
from pydantic.v1 import PathNotExistsError
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.Session import get_db_session
from app.schema.Schemas import ChunkPipelineInit, ChunkPipelineResponse, SemanticSearchRequest, \
    SemanticSearchResponse, SemanticSearchResult, RAGRequest, RAGResponse
from typing import Annotated

from app.indexing.Pipeline import Pipeline
from app.services.RAGService import RAGService
from app.services.SemanticSearch import SemanticSearch

router = APIRouter(prefix="/pipeline")



@router.post("/init", response_model=ChunkPipelineResponse)
async def chunk_pipeline(
    request: ChunkPipelineInit, db: Annotated[AsyncSession, Depends(get_db_session)]
):

    pipeline = Pipeline(extensions=request.extensions, limit=request.limit, root_dir=request.root_dir, db=db)

    try:
        await pipeline.invoke()
    except SQLAlchemyError:

        msg = "Chunk save failed"
        return ChunkPipelineResponse(msg=msg, ok=False)

    except PathNotExistsError:
        msg = "Given Path does not exist"
        return ChunkPipelineResponse(msg=msg, ok=False)


    return ChunkPipelineResponse(msg="Pipeline invoked successfully", ok=True)

@router.post("/semantic-search", response_model=SemanticSearchResponse)
async def search(request: SemanticSearchRequest, db: Annotated[AsyncSession, Depends(get_db_session)]):

    semantic_search = SemanticSearch(db)

    chunks, query_tokens = await semantic_search.search(request.text)

    response = SemanticSearchResponse(
        chunks=[
            SemanticSearchResult(
                content=chunk.content,
                distance=distance,
            )
            for chunk, distance in chunks
        ],
        tokens=query_tokens,
    )

    return response

@router.post("/rag", response_model=RAGResponse)
async def rag(
        request: RAGRequest,
        db: Annotated[AsyncSession, Depends(get_db_session)]
):
    rag_service = RAGService(db)

    answer = await rag_service.query(request.text)
    return RAGResponse(answer=answer)
