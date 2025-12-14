"""
FastAPI application with apps architecture
"""

from fastapi import FastAPI
from apps.users.router import router as users_router
from apps.orders.router import router as orders_router
from apps.products.router import router as products_router
from database import engine, Base

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FastAPI Apps Architecture Example",
    description="Demonstrates feature-based organization for scalable FastAPI projects",
    version="1.0.0"
)

# Include routers from each app
app.include_router(users_router, prefix="/api/users", tags=["users"])
app.include_router(orders_router, prefix="/api/orders", tags=["orders"])
app.include_router(products_router, prefix="/api/products", tags=["products"])


@app.get("/")
def root():
    return {
        "message": "FastAPI with Apps Architecture",
        "apps": ["users", "orders", "products"],
        "docs": "/docs",
        "description": "Each app is self-contained with models, schemas, services, repository, and router"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}
