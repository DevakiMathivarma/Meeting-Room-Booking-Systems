from sqlalchemy import Column,Integer,String,Boolean,Date,Time,DateTime,Enum,ForeignKey,Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db import Base
import enum


#user roles
class UserRole(enum.Enum):
    ADMIN="admin"
    EMPLOYEE="employee"


#booking status
class BookingStatus(enum.Enum):
    SCHEDULED="scheduled"
    COMPLETED="completed"
    CANCELLED="cancelled"


#user table
class User(Base):
    __tablename__="users"

    id=Column(Integer,primary_key=True,index=True)
    name=Column(String(100),nullable=False)
    email=Column(String(255),unique=True,index=True,nullable=False)
    password=Column(String(255),nullable=False)
    role=Column(Enum(UserRole),nullable=False,default=UserRole.EMPLOYEE)
    is_active=Column(Boolean,default=True,nullable=False)
    created_at=Column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    updated_at=Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())

    bookings=relationship("Booking",back_populates="employee")


#meeting room table
class MeetingRoom(Base):
    __tablename__="meeting_rooms"

    id=Column(Integer,primary_key=True,index=True)
    room_name=Column(String(100),nullable=False,unique=True,index=True)
    capacity=Column(Integer,nullable=False)
    floor=Column(Integer,nullable=False)
    amenities=Column(Text,nullable=True)
    is_available=Column(Boolean,default=True,nullable=False)
    is_deleted=Column(Boolean,default=False,nullable=False)
    created_at=Column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    updated_at=Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())

    bookings=relationship("Booking",back_populates="room")


#booking table
class Booking(Base):
    __tablename__="bookings"

    id=Column(Integer,primary_key=True,index=True)
    room_id=Column(Integer,ForeignKey("meeting_rooms.id",ondelete="CASCADE"),nullable=False,index=True)
    employee_id=Column(Integer,ForeignKey("users.id",ondelete="CASCADE"),nullable=False,index=True)
    meeting_title=Column(String(255),nullable=False,index=True)
    booking_date=Column(Date,nullable=False,index=True)
    start_time=Column(Time,nullable=False)
    end_time=Column(Time,nullable=False)
    status=Column(Enum(BookingStatus),default=BookingStatus.SCHEDULED,nullable=False)
    created_at=Column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    updated_at=Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())

    room=relationship("MeetingRoom",back_populates="bookings")
    employee=relationship("User",back_populates="bookings")
    participants=relationship("BookingParticipant",back_populates="booking",cascade="all,delete")


#booking participants table
class BookingParticipant(Base):
    __tablename__="booking_participants"

    id=Column(Integer,primary_key=True,index=True)
    booking_id=Column(Integer,ForeignKey("bookings.id",ondelete="CASCADE"),nullable=False,index=True)
    participant_name=Column(String(100),nullable=False)
    participant_email=Column(String(255),nullable=False)
    created_at=Column(DateTime(timezone=True),server_default=func.now(),nullable=False)

    booking=relationship("Booking",back_populates="participants")