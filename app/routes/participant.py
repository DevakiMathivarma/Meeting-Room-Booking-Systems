from fastapi import APIRouter,Depends,status
from sqlalchemy.orm import Session

from app.db import get_db
from app.auth.auth import get_current_user
from app.models import User
from app.schemas.participant_schema import ParticipantCreateSchema,ParticipantUpdateSchema,ParticipantResponseSchema
from app.services.participant_service import create_participant_service,get_participants_by_booking_service,update_participant_service,delete_participant_service


#participant router
router=APIRouter(prefix="/participants",tags=["Participants"])


#create participant
@router.post("",response_model=ParticipantResponseSchema,status_code=status.HTTP_201_CREATED)
def create_participant(participant:ParticipantCreateSchema,db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    return create_participant_service(participant,current_user,db)


#get participants by booking
@router.get("/booking/{booking_id}",response_model=list[ParticipantResponseSchema],status_code=status.HTTP_200_OK)
def get_participants_by_booking(booking_id:int,db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    return get_participants_by_booking_service(booking_id,current_user,db)


#update participant
@router.put("/{participant_id}",response_model=ParticipantResponseSchema,status_code=status.HTTP_200_OK)
def update_participant(participant_id:int,participant:ParticipantUpdateSchema,db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    return update_participant_service(participant_id,participant,current_user,db)


#delete participant
@router.delete("/{participant_id}",status_code=status.HTTP_200_OK)
def delete_participant(participant_id:int,db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    return delete_participant_service(participant_id,current_user,db)