from fastapi import APIRouter, Depends
from app.schemas.organizations import OrganizationCreate, OrganizationResponse
from app.services.organizations import create_organization

router = APIRouter()

@router.post("/", response_model=OrganizationResponse)
def create_org(data: OrganizationCreate):
    return create_organization(data)
