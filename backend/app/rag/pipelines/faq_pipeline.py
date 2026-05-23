from app.pipelines.base_pipeline import BasePipeline


class FAQPipeline(BasePipeline):

    async def run(self, query: str):

        return {
            "type": "faq",
            "response": f"FAQ response untuk: {query}"
        }