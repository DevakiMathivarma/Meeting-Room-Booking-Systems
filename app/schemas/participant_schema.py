from pydantic import BaseModel,EmailStr,Field,field_validator
from typing import Optional


#base participant schema
class ParticipantBase(BaseModel):
    participant_name:str=Field(...,min_length=3,max_length=100)
    participant_email:EmailStr

    @field_validator("participant_name")
    @classmethod
    def validate_participant_name(cls,value):
        value=value.strip()
        if not value:
            raise ValueError("participant name cannot be empty")
        return value


#create participant schema
class ParticipantCreateSchema(ParticipantBase):
    booking_id:int=Field(...,gt=0)


#update participant schema
class ParticipantUpdateSchema(BaseModel):
    participant_name:Optional[str]=Field(None,min_length=3,max_length=100)
    participant_email:Optional[EmailStr]=None

    @field_validator("participant_name")
    @classmethod
    def validate_participant_name(cls,value):
        if value is not None:
            value=value.strip()
            if not value:
                raise ValueError("participant name cannot be empty")
        return value


#participant response schema
class ParticipantResponseSchema(ParticipantBase):
    id:int
    booking_id:int

    model_config={"from_attributes":True}