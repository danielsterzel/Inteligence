
export interface ChunkPipelineInit
{
    rootDir: string
    limit?: number
    extensions: string[]
}

export interface ChunkPipelineResponse
{
    msg: string
    ok: boolean
}