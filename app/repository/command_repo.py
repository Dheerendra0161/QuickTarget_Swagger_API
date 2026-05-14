from sqlalchemy.orm import Session
from app.models.command import HesCommandRequest


def create_command(db: Session, payload):
    obj = HesCommandRequest(**payload.dict(), status="SUCCESS")
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def get_by_request_id(db: Session, request_id: int):
    return db.query(HesCommandRequest).filter(
        HesCommandRequest.request_id == request_id
    ).first()


def get_filtered(db: Session, meterNo, commandType, commandValue):
    query = db.query(HesCommandRequest)

    if meterNo:
        query = query.filter(HesCommandRequest.meter_no == meterNo)

    if commandType:
        query = query.filter(HesCommandRequest.command_type == commandType)

    if commandValue:
        query = query.filter(HesCommandRequest.command_value == commandValue)

    return query.all()