from fastapi import FastAPI

from app.api.routes.chat import router as chat_router
from app.api.routes.upload import router as upload_router


app = FastAPI(
    title="DELBot API",
    version="1.0.0"
)


# chat routes
app.include_router(chat_router)

# upload routes
app.include_router(upload_router)


@app.get("/")
async def root():

    return {
        "message": "DELBot API is running"
    }