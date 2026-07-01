from fastapi import HTTPException,status
from sqlalchemy.orm import Session

from app.models import Booking,BookingParticipant,BookingStatus,User,UserRole
from app.schemas.participant_schema import ParticipantCreateSchema,ParticipantUpdateSchema


#create participant
def create_participant_service(participant:ParticipantCreateSchema,current_user:User,db:Session):

    #check booking exists
    booking=db.query(Booking).filter(
        Booking.id==participant.booking_id
    ).first()

    if booking is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="booking not found"
        )

    #employee can manage only own booking
    if current_user.role==UserRole.EMPLOYEE and booking.employee_id!=current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="you can add participants only to your own booking"
        )

    #completed booking validation
    if booking.status==BookingStatus.COMPLETED:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="cannot add participants to completed booking"
        )

    #cancelled booking validation
    if booking.status==BookingStatus.CANCELLED:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="cannot add participants to cancelled booking"
        )

    #check duplicate participant email
    existing_participant=db.query(BookingParticipant).filter(
        BookingParticipant.booking_id==participant.booking_id,
        BookingParticipant.participant_email==participant.participant_email
    ).first()

    if existing_participant:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="participant email already exists for this booking"
        )

    #create participant
    new_participant=BookingParticipant(
        booking_id=participant.booking_id,
        participant_name=participant.participant_name,
        participant_email=participant.participant_email
    )

    db.add(new_participant)
    db.commit()
    db.refresh(new_participant)

    return new_participant


#get participants by booking
def get_participants_by_booking_service(booking_id:int,current_user:User,db:Session):

    #check booking exists
    booking=db.query(Booking).filter(
        Booking.id==booking_id
    ).first()

    if booking is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="booking not found"
        )

    #employee can view only own booking participants
    if current_user.role==UserRole.EMPLOYEE and booking.employee_id!=current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="you can view only your own booking participants"
        )

    participants=db.query(BookingParticipant).filter(
        BookingParticipant.booking_id==booking_id
    ).all()

    return participants

#update participant
def update_participant_service(participant_id:int,participant:ParticipantUpdateSchema,current_user:User,db:Session):

    #find participant
    existing_participant=db.query(BookingParticipant).filter(
        BookingParticipant.id==participant_id
    ).first()

    if existing_participant is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="participant not found"
        )

    #find booking
    booking=db.query(Booking).filter(
        Booking.id==existing_participant.booking_id
    ).first()

    if booking is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="booking not found"
        )

    #employee can update only own booking participants
    if current_user.role==UserRole.EMPLOYEE and booking.employee_id!=current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="you can update only your own booking participants"
        )

    #completed booking validation
    if booking.status==BookingStatus.COMPLETED:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="cannot update participant for completed booking"
        )

    #cancelled booking validation
    if booking.status==BookingStatus.CANCELLED:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="cannot update participant for cancelled booking"
        )

    #check duplicate participant email
    if participant.participant_email is not None:

        duplicate_participant=db.query(BookingParticipant).filter(
            BookingParticipant.booking_id==booking.id,
            BookingParticipant.participant_email==participant.participant_email,
            BookingParticipant.id!=participant_id
        ).first()

        if duplicate_participant:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="participant email already exists for this booking"
            )

    #update participant
    update_data=participant.model_dump(exclude_unset=True)

    for key,value in update_data.items():
        setattr(existing_participant,key,value)

    db.commit()
    db.refresh(existing_participant)

    return existing_participant


#delete participant
def delete_participant_service(participant_id:int,current_user:User,db:Session):

    #find participant
    existing_participant=db.query(BookingParticipant).filter(
        BookingParticipant.id==participant_id
    ).first()

    if existing_participant is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="participant not found"
        )

    #find booking
    booking=db.query(Booking).filter(
        Booking.id==existing_participant.booking_id
    ).first()

    if booking is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="booking not found"
        )

    #employee can delete only own booking participants
    if current_user.role==UserRole.EMPLOYEE and booking.employee_id!=current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="you can delete only your own booking participants"
        )

    #completed booking validation
    if booking.status==BookingStatus.COMPLETED:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="cannot delete participant from completed booking"
        )

    #cancelled booking validation
    if booking.status==BookingStatus.CANCELLED:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="cannot delete participant from cancelled booking"
        )

    db.delete(existing_participant)
    db.commit()

    return {
        "message":"participant deleted successfully"
    }