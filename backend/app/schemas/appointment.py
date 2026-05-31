import datetime as dt

from pydantic import BaseModel


class AppointmentCreate(BaseModel):
    master_id: int
    service_id: int
    appointment_date: dt.date
    start_time: dt.time
    comment: str | None = None


class AppointmentStatusUpdate(BaseModel):
    status: str


class AppointmentResponse(BaseModel):
    id: int
    client_id: int
    client_name: str | None = None
    master_id: int
    master_name: str | None = None
    service_id: int
    service_name: str | None = None
    appointment_date: dt.date
    start_time: dt.time
    end_time: dt.time
    status: str
    comment: str | None
    created_at: dt.datetime | None = None

    model_config = {"from_attributes": True}
