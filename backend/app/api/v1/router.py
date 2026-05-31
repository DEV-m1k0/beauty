from fastapi import APIRouter

from app.api.v1.endpoints import (
    ai_advisor,
    appointments,
    auth,
    categories,
    masters,
    reviews,
    services,
    working_hours,
)

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["Auth"])
api_router.include_router(categories.router, prefix="/categories", tags=["Categories"])
api_router.include_router(services.router, prefix="/services", tags=["Services"])
api_router.include_router(masters.router, prefix="/masters", tags=["Masters"])
api_router.include_router(appointments.router, prefix="/appointments", tags=["Appointments"])
api_router.include_router(reviews.router, prefix="/reviews", tags=["Reviews"])
api_router.include_router(working_hours.router, prefix="/working-hours", tags=["Working Hours"])
api_router.include_router(ai_advisor.router, prefix="/ai", tags=["AI"])
