from fastapi import FastAPI
from scalar_fastapi import get_scalar_api_reference
from app.routes.products import product_router


app = FastAPI(
    title="FastAPI",
    description="FastAPI is a modern, fast (high-performance) web framework for building APIs with Python 3.6+ based on standard Python type hints.",
    version="1.0.0",
)

app.include_router(product_router, tags=["Products"])

@app.get("/scalar")
async def scalar_html():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title=app.title
    )