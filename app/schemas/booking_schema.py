from pydantic import BaseModel,Field,field_validator,model_validator
from typing import Optional
from datetime import date,time
from enum import Enum


#booking status
class BookingStatus(str,Enum):
    SCHEDULED="scheduled"
    COMPLETED="completed"
    CANCELLED="cancelled"


#base booking schema
class BookingBase(BaseModel):
    room_id:int=Field(...,gt=0)
    meeting_title:str=Field(...,min_length=3,max_length=255)
    booking_date:date
    start_time:time
    end_time:time

    @field_validator("meeting_title")
    @classmethod
    def validate_meeting_title(cls,value):
        value=value.strip()
        if not value:
            raise ValueError("meeting title cannot be empty")
        return value

    @field_validator("booking_date")
    @classmethod
    def validate_booking_date(cls,value):
        if value<date.today():
            raise ValueError("booking date cannot be in the past")
        return value

    @model_validator(mode="after")
    def validate_booking_time(self):
        if self.start_time>=self.end_time:
            raise ValueError("start time must be earlier than end time")
        return self


#create booking schema
class BookingCreateSchema(BookingBase):
    pass


#update booking schema
class BookingUpdateSchema(BaseModel):
    room_id:Optional[int]=Field(None,gt=0)
    meeting_title:Optional[str]=Field(None,min_length=3,max_length=255)
    booking_date:Optional[date]=None
    start_time:Optional[time]=None
    end_time:Optional[time]=None
    status:Optional[BookingStatus]=None

    @field_validator("meeting_title")
    @classmethod
    def validate_meeting_title(cls,value):
        if value is not None:
            value=value.strip()
            if not value:
                raise ValueError("meeting title cannot be empty")
        return value

    @field_validator("booking_date")
    @classmethod
    def validate_booking_date(cls,value):
        if value is not None and value<date.today():
            raise ValueError("booking date cannot be in the past")
        return value

    @model_validator(mode="after")
    def validate_booking_time(self):
        if self.start_time is not None and self.end_time is not None:
            if self.start_time>=self.end_time:
                raise ValueError("start time must be earlier than end time")
        return self


#booking response schema
class BookingResponseSchema(BookingBase):
    id:int
    employee_id:int
    status:BookingStatus

    model_config={"from_attributes":True}


#booking search schema
class BookingSearchSchema(BaseModel):
    booking_date:Optional[date]=None
    room_id:Optional[int]=Field(None,gt=0)
    meeting_title:Optional[str]=None
    page:int=Field(1,ge=1)
    limit:int=Field(10,ge=1,le=100)


#booking history response schema
class BookingHistorySchema(BaseModel):
    id:int
    meeting_title:str
    booking_date:date
    start_time:time
    end_time:time
    room_id:int
    employee_id:int
    status:BookingStatus

    model_config={"from_attributes":True}