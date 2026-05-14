from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional

# DB + Schemas
from app.db.session import get_db
from app.schemas.command import CommandRequest, CommandResponse

# Services
from app.services.command_service import (
    create_command_service,
    get_command_by_id_service,
    get_filtered_service
)

# ✅ NEW AUTH (HTTP Bearer)
from app.core.deps import get_current_user


router = APIRouter(tags=["Commands"])

# ---------------- POST API ----------------
@router.post("/RequestOnDemandData", response_model=CommandResponse)
def create_command(
    payload: CommandRequest,
    db: Session = Depends(get_db),
    user: str = Depends(get_current_user)   # 🔒 Protected
):
    obj = create_command_service(db, payload)

    return {
        "request_id": obj.request_id,
        "status": obj.status
    }


# ---------------- GET API ----------------
@router.get("/RequestOnDemandData")
def get_command(
    request_id: Optional[int] = Query(None),
    meterNo: Optional[str] = Query(None),
    commandType: Optional[int] = Query(None),
    commandValue: Optional[str] = Query(None),
    db: Session = Depends(get_db),
    user: str = Depends(get_current_user)   # 🔒 Protected
):
    if request_id:
        obj = get_command_by_id_service(db, request_id)
        if not obj:
            raise HTTPException(status_code=404, detail="Not found")
        return obj

    return get_filtered_service(db, meterNo, commandType, commandValue)