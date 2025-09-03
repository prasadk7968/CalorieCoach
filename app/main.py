from fastapi import FastAPI
from app.routers import auth, organizations, users, meals, meal_plans, transactions
from app.database import engine, Base
from fastapi.middleware.cors import CORSMiddleware
import logging

app = FastAPI(title="CalorieCoach Multi-Tenant Nutrition Platform", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(auth.router, prefix="/api/v1/auth", tags=["Auth"])
app.include_router(organizations.router, prefix="/api/v1/orgs", tags=["Organizations"])
app.include_router(users.router, prefix="/api/v1/users", tags=["Users"])
app.include_router(meals.router, prefix="/api/v1/meals", tags=["Meals"])
app.include_router(meal_plans.router, prefix="/api/v1/meal-plans", tags=["Meal Plans"])
app.include_router(transactions.router, prefix="/api/v1/transactions", tags=["Transactions"])

# Logging
logging.basicConfig(level=logging.INFO)

@app.get("/api/v1/health")
def health_check():
    return {"status": "ok"}
