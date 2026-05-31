import datetime as dt

from pydantic import BaseModel


class WorkingHourCreate(BaseModel):
    master_id: int
    weekday: int
    start_time: dt.time
    end_time: dt.time
    is_day_off: bool = False


class WorkingHourUpdate(BaseModel):
    weekday: int | None = None
    start_time: dt.time | None = None
    end_time: dt.time | None = None
    is_day_off: bool | None = None


class WorkingHourResponse(BaseModel):
    id: int
    master_id: int
    weekday: int
    start_time: dt.time
    end_time: dt.time
    is_day_off: bool

    model_config = {"from_attributes": True}
