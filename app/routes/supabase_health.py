from fastapi import APIRouter
from app.services.supabase_service import supabase_service

router = APIRouter()

@router.get("/health/supabase")
def supabase_health():
    return supabase_service.health_status() 