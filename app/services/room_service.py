from fastapi import HTTPException,status
from sqlalchemy.orm import Session
from app.models import MeetingRoom
from app.schemas.room_schema import RoomCreateSchema,RoomUpdateSchema


#create room
def create_room_service(room:RoomCreateSchema,db:Session):

    #check room name already exists
    existing_room=db.query(MeetingRoom).filter(
        MeetingRoom.room_name==room.room_name,
        MeetingRoom.is_deleted==False
    ).first()

    if existing_room:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="room name already exists"
        )

    #create room
    new_room=MeetingRoom(
        room_name=room.room_name,
        capacity=room.capacity,
        floor=room.floor,
        amenities=room.amenities,
        is_available=room.is_available
    )

    db.add(new_room)
    db.commit()
    db.refresh(new_room)

    return new_room


#get all rooms
def get_all_rooms_service(page:int,limit:int,db:Session):

    #calculate skip value
    skip=(page-1)*limit

    #get rooms
    rooms=db.query(MeetingRoom).filter(
        MeetingRoom.is_deleted==False
    ).offset(skip).limit(limit).all()

    return rooms


#get room by id
def get_room_by_id_service(room_id:int,db:Session):

    #find room
    room=db.query(MeetingRoom).filter(
        MeetingRoom.id==room_id,
        MeetingRoom.is_deleted==False
    ).first()

    if room is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="room not found"
        )

    return room

#update room

def update_room_service(room_id:int,room:RoomUpdateSchema,db:Session):

    #find room
    existing_room=db.query(MeetingRoom).filter(
        MeetingRoom.id==room_id,
        MeetingRoom.is_deleted==False
    ).first()

    if existing_room is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="room not found"
        )

    #check room name already exists
    if room.room_name is not None:

        duplicate_room=db.query(MeetingRoom).filter(
            MeetingRoom.room_name==room.room_name,
            MeetingRoom.id!=room_id,
            MeetingRoom.is_deleted==False
        ).first()

        if duplicate_room:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="room name already exists"
            )

    #update room details
    update_data=room.model_dump(exclude_unset=True)

    for key,value in update_data.items():
        setattr(existing_room,key,value)

    db.commit()
    db.refresh(existing_room)

    return existing_room


#soft delete room
def delete_room_service(room_id:int,db:Session):

    #find room
    existing_room=db.query(MeetingRoom).filter(
        MeetingRoom.id==room_id,
        MeetingRoom.is_deleted==False
    ).first()

    if existing_room is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="room not found"
        )

    #soft delete room
    existing_room.is_deleted=True
    existing_room.is_available=False

    db.commit()

    return {
        "message":"room deleted successfully"
    }