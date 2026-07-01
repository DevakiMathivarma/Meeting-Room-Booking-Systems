from fastapi import APIRouter,Depends,status,Query
from sqlalchemy.orm import Session

from app.db import get_db
from app.auth.auth import admin_required
from app.schemas.room_schema import RoomCreateSchema,RoomUpdateSchema,RoomResponseSchema
from app.services.room_service import create_room_service,get_all_rooms_service,get_room_by_id_service,update_room_service,delete_room_service


#room router
router=APIRouter(
    prefix="/rooms",
    tags=["Meeting Rooms"]
)


#create room
@router.post(
    "",
    response_model=RoomResponseSchema,
    status_code=status.HTTP_201_CREATED
)
def create_room(
    room:RoomCreateSchema,
    db:Session=Depends(get_db),
    current_user=Depends(admin_required)
):
    return create_room_service(room,db)


#get all rooms
@router.get(
    "",
    response_model=list[RoomResponseSchema],
    status_code=status.HTTP_200_OK
)
def get_all_rooms(
    page:int=Query(1,ge=1),
    limit:int=Query(10,ge=1,le=100),
    db:Session=Depends(get_db),
    current_user=Depends(admin_required)
):
    return get_all_rooms_service(page,limit,db)


#get room by id
@router.get(
    "/{room_id}",
    response_model=RoomResponseSchema,
    status_code=status.HTTP_200_OK
)
def get_room_by_id(
    room_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(admin_required)
):
    return get_room_by_id_service(room_id,db)


#update room
@router.put(
    "/{room_id}",
    response_model=RoomResponseSchema,
    status_code=status.HTTP_200_OK
)
def update_room(
    room_id:int,
    room:RoomUpdateSchema,
    db:Session=Depends(get_db),
    current_user=Depends(admin_required)
):
    return update_room_service(room_id,room,db)


#delete room
@router.delete(
    "/{room_id}",
    status_code=status.HTTP_200_OK
)
def delete_room(
    room_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(admin_required)
):
    return delete_room_service(room_id,db)