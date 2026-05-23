from app.pipelines.base_pipeline import BasePipeline


class DocumentPipeline(BasePipeline):

    async def run(self, query: str):

        return {
            "type": "document_qa",
            "response": f"Document analysis untuk: {query}"
        }