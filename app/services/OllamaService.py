
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage
from pathlib import Path
from app.core.Config import settings

class OllamaService:

    def __init__(self):
        self.model = ChatOllama(
            model="llama3.2:3b",
            temperature=0
        )

    async def generate(self, question: str, context: str) -> str:

        file = Path(settings.prompt_template_path)
        file_content = file.read_text()
        messages = [
            SystemMessage(
                content=file_content
            ),
            HumanMessage(
                content=f"""CONTEXT: {context}\n QUESTION: {question}"""
            )
        ]

        response = await self.model.ainvoke(messages)

        return str(response.content)