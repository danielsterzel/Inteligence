

import {Layers} from "lucide-react"
import { MarkdownFileList } from "./MarkdownFileList"

export function CurrentDirectory()
{
    return(
    <div className="bg-card rounded-2xl p-8 flex flex-col">
        <div className="flex gap-6">
            <Layers strokeWidth={0.4} className="w-32 h-32"/>
            <div className="text-zinc-400 flex flex-col gap-2">
                <p className="">Current loaded repository: </p>
                <p className="text-4xl text-white tracking-wide">Documents</p>
                <p>total files: 32</p>
            </div>
        </div>
        
        <MarkdownFileList/>
    </div>
    )
}