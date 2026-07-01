from fastapi import HTTPException,status
from sqlalchemy.orm import Session

from app.models import Booking,MeetingRoom,BookingStatus,User,UserRole
from app.schemas.booking_schema import BookingCreateSchema,BookingUpdateSchema


#create booking
def create_booking_service(booking:BookingCreateSchema,current_user:User,db:Session):

    #check room exists
    room=db.query(MeetingRoom).filter(
        MeetingRoom.id==booking.room_id,
        MeetingRoom.is_deleted==False
    ).first()

    if room is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="room not found"
        )

    #check room availability
    if not room.is_available:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="room is not available"
        )

    #check overlapping bookings
    overlapping_booking=db.query(Booking).filter(
        Booking.room_id==booking.room_id,
        Booking.booking_date==booking.booking_date,
        Booking.status!=BookingStatus.CANCELLED,
        Booking.start_time<booking.end_time,
        Booking.end_time>booking.start_time
    ).first()

    if overlapping_booking:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="room is already booked for the selected time"
        )

    #create booking
    new_booking=Booking(
        room_id=booking.room_id,
        employee_id=current_user.id,
        meeting_title=booking.meeting_title,
        booking_date=booking.booking_date,
        start_time=booking.start_time,
        end_time=booking.end_time,
        status=BookingStatus.SCHEDULED
    )

    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)

    return new_booking


#get all bookings
def get_all_bookings_service(
    page:int,
    limit:int,
    current_user:User,
    booking_date=None,
    room_id=None,
    meeting_title=None,
    db:Session=None
):

    #calculate skip
    skip=(page-1)*limit

    query=db.query(Booking)

    #employee can view only own bookings
    if current_user.role==UserRole.EMPLOYEE:
        query=query.filter(
            Booking.employee_id==current_user.id
        )

    #filter by booking date
    if booking_date is not None:
        query=query.filter(
            Booking.booking_date==booking_date
        )

    #filter by room
    if room_id is not None:
        query=query.filter(
            Booking.room_id==room_id
        )

    #search meeting title
    if meeting_title is not None:
        query=query.filter(
            Booking.meeting_title.ilike(f"%{meeting_title}%")
        )

    bookings=query.offset(skip).limit(limit).all()

    return bookings


#get booking by id
def get_booking_by_id_service(
    booking_id:int,
    current_user:User,
    db:Session
):

    #find booking
    booking=db.query(Booking).filter(
        Booking.id==booking_id
    ).first()

    if booking is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="booking not found"
        )

    #employee can view only own booking
    if current_user.role==UserRole.EMPLOYEE and booking.employee_id!=current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="you can view only your own bookings"
        )

    return booking

#update booking
def update_booking_service(booking_id:int,booking:BookingUpdateSchema,current_user:User,db:Session):

    #find booking
    existing_booking=db.query(Booking).filter(Booking.id==booking_id).first()

    if existing_booking is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="booking not found"
        )

    #employee can update only own booking
    if current_user.role==UserRole.EMPLOYEE and existing_booking.employee_id!=current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="you can update only your own bookings"
        )

    #completed booking cannot be updated
    if existing_booking.status==BookingStatus.COMPLETED:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="completed booking cannot be updated"
        )

    #validate room
    room_id=booking.room_id if booking.room_id is not None else existing_booking.room_id

    room=db.query(MeetingRoom).filter(
        MeetingRoom.id==room_id,
        MeetingRoom.is_deleted==False
    ).first()

    if room is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="room not found"
        )

    if not room.is_available:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="room is not available"
        )

    #validate booking values
    booking_date=booking.booking_date if booking.booking_date is not None else existing_booking.booking_date
    start_time=booking.start_time if booking.start_time is not None else existing_booking.start_time
    end_time=booking.end_time if booking.end_time is not None else existing_booking.end_time

    #check overlapping bookings
    overlapping_booking=db.query(Booking).filter(
        Booking.room_id==room_id,
        Booking.booking_date==booking_date,
        Booking.id!=booking_id,
        Booking.status!=BookingStatus.CANCELLED,
        Booking.start_time<end_time,
        Booking.end_time>start_time
    ).first()

    if overlapping_booking:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="room is already booked for the selected time"
        )

    #update booking
    update_data=booking.model_dump(exclude_unset=True)

    for key,value in update_data.items():
        setattr(existing_booking,key,value)

    db.commit()
    db.refresh(existing_booking)

    return existing_booking


#cancel booking
def delete_booking_service(booking_id:int,current_user:User,db:Session):

    #find booking
    existing_booking=db.query(Booking).filter(
        Booking.id==booking_id
    ).first()

    if existing_booking is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="booking not found"
        )

    #employee can cancel only own booking
    if current_user.role==UserRole.EMPLOYEE and existing_booking.employee_id!=current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="you can cancel only your own bookings"
        )

    #already cancelled
    if existing_booking.status==BookingStatus.CANCELLED:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="booking already cancelled"
        )

    #cancel booking
    existing_booking.status=BookingStatus.CANCELLED

    db.commit()
    db.refresh(existing_booking)

    return {
        "message":"booking cancelled successfully"
    }