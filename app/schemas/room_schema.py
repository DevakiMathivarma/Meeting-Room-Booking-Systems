from pydantic import BaseModel,Field,field_validator
from typing import Optional


#base room schema
class RoomBase(BaseModel):
    room_name:str=Field(...,min_length=2,max_length=100)
    capacity:int=Field(...,gt=0,le=500)
    floor:int=Field(...,ge=0,le=100)
    amenities:Optional[str]=Field(None,max_length=1000)
    is_available:bool=True

    @field_validator("room_name")
    @classmethod
    def validate_room_name(cls,value):
        value=value.strip()
        if not value:
            raise ValueError("room name cannot be empty")
        return value

    @field_validator("amenities")
    @classmethod
    def validate_amenities(cls,value):
        if value is not None:
            value=value.strip()
            if value=="":
                return None
        return value


#create room schema
class RoomCreateSchema(RoomBase):
    pass


#update room schema
class RoomUpdateSchema(BaseModel):
    room_name:Optional[str]=Field(None,min_length=2,max_length=100)
    capacity:Optional[int]=Field(None,gt=0,le=500)
    floor:Optional[int]=Field(None,ge=0,le=100)
    amenities:Optional[str]=Field(None,max_length=1000)
    is_available:Optional[bool]=None

    @field_validator("room_name")
    @classmethod
    def validate_room_name(cls,value):
        if value is not None:
            value=value.strip()
            if not value:
                raise ValueError("room name cannot be empty")
        return value

    @field_validator("amenities")
    @classmethod
    def validate_amenities(cls,value):
        if value is not None:
            value=value.strip()
            if value=="":
                return None
        return value


#room response schema
class RoomResponseSchema(RoomBase):
    id:int
    is_deleted:bool

    model_config={"from_attributes":True}