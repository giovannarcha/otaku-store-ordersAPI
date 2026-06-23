from fastapi import FastAPI
from app.routes.pedidos import router as pedidos_router

app = FastAPI(
    title="Anime Figure Orders API",
    version="1.0.0"
)

app.include_router(pedidos_router)


@app.get("/")
async def root():
    return {"message": "Anime Figure Orders API"}