from datetime import date
from typing import Optional

from fastapi import APIRouter,Depends,Query,status
from sqlalchemy.orm import Session

from app.db import get_db
from app.auth.auth import get_current_user
from app.models import User
from app.schemas.booking_schema import BookingCreateSchema,BookingUpdateSchema,BookingResponseSchema
from app.services.booking_service import create_booking_service,get_all_bookings_service,get_booking_by_id_service,update_booking_service,delete_booking_service


#booking router
router=APIRouter(prefix="/bookings",tags=["Bookings"])


#create booking
@router.post("",response_model=BookingResponseSchema,status_code=status.HTTP_201_CREATED)
def create_booking(booking:BookingCreateSchema,db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    return create_booking_service(booking,current_user,db)


#get all bookings
@router.get("",response_model=list[BookingResponseSchema],status_code=status.HTTP_200_OK)
def get_all_bookings(page:int=Query(1,ge=1),limit:int=Query(10,ge=1,le=100),booking_date:Optional[date]=Query(None),room_id:Optional[int]=Query(None,gt=0),meeting_title:Optional[str]=Query(None),db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    return get_all_bookings_service(page,limit,current_user,booking_date,room_id,meeting_title,db)


#get booking by id
@router.get("/{booking_id}",response_model=BookingResponseSchema,status_code=status.HTTP_200_OK)
def get_booking_by_id(booking_id:int,db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    return get_booking_by_id_service(booking_id,current_user,db)


#update booking
@router.put("/{booking_id}",response_model=BookingResponseSchema,status_code=status.HTTP_200_OK)
def update_booking(booking_id:int,booking:BookingUpdateSchema,db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    return update_booking_service(booking_id,booking,current_user,db)


#cancel booking
@router.delete("/{booking_id}",status_code=status.HTTP_200_OK)
def delete_booking(booking_id:int,db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    return delete_booking_service(booking_id,current_user,db)