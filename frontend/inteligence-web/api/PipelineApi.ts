
import type { ChunkPipelineInit, ChunkPipelineResponse } from "@/type";

const API_PREFIX = "http://127.0.0.1:8000/pipeline"

export async function initPipeline(init: ChunkPipelineInit) : Promise<ChunkPipelineResponse | null>
{
    try{
        const res = await fetch(`${API_PREFIX}/init`, {
            "method": "POST",
            "headers": {"Content-Type": "application/json"},
            "body": JSON.stringify(init)

        })
        if(!res.ok)
        {
            throw new Error(`HTTP: ${res.status}`);
        }

        const data = await res.json();
        return data as ChunkPipelineResponse

    }
    catch(e){
        console.error(e)
        return null;
    }



}