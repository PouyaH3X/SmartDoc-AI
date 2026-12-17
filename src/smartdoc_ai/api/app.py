from fastapi import FastAPI

app = FastAPI(
    title="SamrtDoc AI",
    description="AI-powered document analysis platform",
    version="0.1.0"
)


@app.get("/health")
async def health_check() -> dict[str, str]:
    return {"status": "ok"}
