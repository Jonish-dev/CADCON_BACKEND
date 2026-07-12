from fastapi import FastAPI
from app.api.router import api_router
# from core.config import settings




app = FastAPI(
    # title=settings.app_name,
    # version=settings.app_version,
    description="AI-powered CAD Generation Backend"
)

app.include_router(api_router)


@app.get("/")
async def root():
    return {
        "message": "CADCON Backend Running"
    }
@app.get("/config")
async def get_config():
    return {
        # "app_name": settings.app_name,
        # "upload_dir": settings.upload_dir,
        # "max_upload_size": settings.max_upload_size
    }