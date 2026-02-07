from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.auth.router import router as auth_router
from app.categories.router import router as categories_router
from app.config import settings
from app.content.router import router as content_router
from app.progress.router import router as progress_router
from app.users.router import router as users_router

app = FastAPI(
    title="Apprends-moi IA",
    description="Application éducative sur l'IA adaptée par profil utilisateur",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_URL],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(categories_router)
app.include_router(content_router)
app.include_router(progress_router)


@app.get("/health")
async def health_check():
    return {"status": "ok"}
