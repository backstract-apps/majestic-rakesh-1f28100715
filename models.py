from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    username = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    user_role = Column(String, primary_key=False )
    last_login = Column(DateTime, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Operatives(Base):
    __tablename__ = 'operatives'
    id = Column(Integer, primary_key=True, autoincrement=True )
    code_name = Column(String, primary_key=False )
    skill_level = Column(Integer, primary_key=False )
    stealth_score = Column(Integer, primary_key=False )
    success_rate = Column(Float, primary_key=False )
    performance_rating = Column(String, primary_key=False )
    is_available = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Targets(Base):
    __tablename__ = 'targets'
    id = Column(Integer, primary_key=True, autoincrement=True )
    target_name = Column(String, primary_key=False )
    difficulty = Column(String, primary_key=False )
    reward_value = Column(Integer, primary_key=False )
    baseline_probability = Column(Float, primary_key=False )
    background_notes = Column(String, primary_key=False )
    manager_id = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Assignments(Base):
    __tablename__ = 'assignments'
    id = Column(Integer, primary_key=True, autoincrement=True )
    target_id = Column(Integer, primary_key=False )
    manager_id = Column(Integer, primary_key=False )
    status = Column(String, primary_key=False )
    start_time = Column(DateTime, primary_key=False )
    actual_completion = Column(DateTime, primary_key=False )
    final_success_rate = Column(Float, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class OperativeAssignments(Base):
    __tablename__ = 'operative_assignments'
    assignment_id = Column(Integer, primary_key=True )
    operative_id = Column(Integer, primary_key=True )
    role_in_mission = Column(String, primary_key=False )
    performance_score = Column(Integer, primary_key=False )


class AuditLogs(Base):
    __tablename__ = 'audit_logs'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    action_type = Column(String, primary_key=False )
    details_json = Column(String, primary_key=False )
    timestamp = Column(DateTime, primary_key=False )


