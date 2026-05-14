from sqlalchemy.orm import Session
from app.repository.command_repo import (
    create_command,
    get_by_request_id,
    get_filtered
)

def create_command_service(db: Session, payload):
    return create_command(db, payload)


def get_command_by_id_service(db: Session, request_id):
    return get_by_request_id(db, request_id)


def get_filtered_service(db: Session, meterNo, commandType, commandValue):
    return get_filtered(db, meterNo, commandType, commandValue)