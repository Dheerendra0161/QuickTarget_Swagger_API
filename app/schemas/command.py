from pydantic import BaseModel


class CommandRequest(BaseModel):
    meter_no: str
    command_type: int
    command_value: str
    request_id: int


class CommandResponse(BaseModel):
    request_id: int
    status: str