import os
from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.routes.tasks_routes import router as tasks_router

load_dotenv()

app = FastAPI(title="Task & Project Management API", version="1.0.0")


@app.get("/health")
def health_check():
    return {"status": "ok"}


app.include_router(tasks_router)


@app.exception_handler(404)
async def not_found_handler(request: Request, exc):
    return JSONResponse(
        status_code=404,
        content={"error": f"Route not found: {request.method} {request.url.path}"},
    )


if __name__ == "__main__":
    import uvicorn

    port = int(os.getenv("PORT", "8000"))
    uvicorn.run("app.main:app", host="0.0.0.0", port=port, reload=True)