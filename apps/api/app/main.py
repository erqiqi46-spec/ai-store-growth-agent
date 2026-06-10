from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.modules.analytics.router import router as analytics_router
from app.modules.ai_director.router import router as director_router
from app.modules.auth.router import router as auth_router
from app.modules.auto_edit.router import router as edit_router
from app.modules.auto_publish.router import router as publish_router
from app.modules.auto_script.router import router as script_router
from app.modules.content_planner.router import router as planner_router
from app.modules.stores.router import router as stores_router
from app.modules.store_diagnosis.router import router as store_diagnosis_router
from app.modules.trend_radar.router import router as trend_router
from app.modules.viral_sense.router import router as viral_router

app = FastAPI(title="AI Store Growth Agent", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

API_PREFIX = "/api/v1"

app.include_router(auth_router, prefix=API_PREFIX)
app.include_router(stores_router, prefix=API_PREFIX)
app.include_router(store_diagnosis_router, prefix=API_PREFIX)
app.include_router(trend_router, prefix=API_PREFIX)
app.include_router(viral_router, prefix=API_PREFIX)
app.include_router(planner_router, prefix=API_PREFIX)
app.include_router(director_router, prefix=API_PREFIX)
app.include_router(script_router, prefix=API_PREFIX)
app.include_router(edit_router, prefix=API_PREFIX)
app.include_router(publish_router, prefix=API_PREFIX)
app.include_router(analytics_router, prefix=API_PREFIX)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
