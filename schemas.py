from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    username: Optional[str]=None
    password_hash: Optional[str]=None
    user_role: Optional[str]=None
    last_login: Optional[Any]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    username: Optional[str]=None
    password_hash: Optional[str]=None
    user_role: Optional[str]=None
    last_login: Optional[Any]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Operatives(BaseModel):
    code_name: Optional[str]=None
    skill_level: Optional[int]=None
    stealth_score: Optional[int]=None
    success_rate: Optional[float]=None
    performance_rating: Optional[str]=None
    is_available: Optional[int]=None
    created_at: Optional[Any]=None


class ReadOperatives(BaseModel):
    code_name: Optional[str]=None
    skill_level: Optional[int]=None
    stealth_score: Optional[int]=None
    success_rate: Optional[float]=None
    performance_rating: Optional[str]=None
    is_available: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Targets(BaseModel):
    target_name: Optional[str]=None
    difficulty: Optional[str]=None
    reward_value: Optional[int]=None
    baseline_probability: Optional[float]=None
    background_notes: Optional[str]=None
    manager_id: Optional[int]=None
    created_at: Optional[Any]=None


class ReadTargets(BaseModel):
    target_name: Optional[str]=None
    difficulty: Optional[str]=None
    reward_value: Optional[int]=None
    baseline_probability: Optional[float]=None
    background_notes: Optional[str]=None
    manager_id: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Assignments(BaseModel):
    target_id: Optional[int]=None
    manager_id: Optional[int]=None
    status: Optional[str]=None
    start_time: Optional[Any]=None
    actual_completion: Optional[Any]=None
    final_success_rate: Optional[float]=None
    created_at: Optional[Any]=None


class ReadAssignments(BaseModel):
    target_id: Optional[int]=None
    manager_id: Optional[int]=None
    status: Optional[str]=None
    start_time: Optional[Any]=None
    actual_completion: Optional[Any]=None
    final_success_rate: Optional[float]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class OperativeAssignments(BaseModel):
    assignment_id: int
    operative_id: int
    role_in_mission: Optional[str]=None
    performance_score: Optional[int]=None


class ReadOperativeAssignments(BaseModel):
    assignment_id: int
    operative_id: int
    role_in_mission: Optional[str]=None
    performance_score: Optional[int]=None
    class Config:
        from_attributes = True


class AuditLogs(BaseModel):
    user_id: Optional[int]=None
    action_type: Optional[str]=None
    details_json: Optional[str]=None
    timestamp: Optional[Any]=None


class ReadAuditLogs(BaseModel):
    user_id: Optional[int]=None
    action_type: Optional[str]=None
    details_json: Optional[str]=None
    timestamp: Optional[Any]=None
    class Config:
        from_attributes = True




class PostAuditLogs(BaseModel):
    user_id: Optional[int]=None
    action_type: Optional[str]=None
    details_json: Optional[str]=None
    timestamp: Optional[str]=None

    class Config:
        from_attributes = True



class PostAssignments(BaseModel):
    target_id: Optional[int]=None
    manager_id: Optional[int]=None
    status: Optional[str]=None
    start_time: Optional[str]=None
    actual_completion: Optional[str]=None
    final_success_rate: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutAssignmentsId(BaseModel):
    id: int = Field(...)
    target_id: Optional[int]=None
    manager_id: Optional[int]=None
    status: Optional[str]=None
    start_time: Optional[str]=None
    actual_completion: Optional[str]=None
    final_success_rate: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostOperativeAssignments(BaseModel):
    assignment_id: int = Field(...)
    operative_id: int = Field(...)
    role_in_mission: Optional[str]=None
    performance_score: Optional[int]=None

    class Config:
        from_attributes = True



class PutAuditLogsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    action_type: Optional[str]=None
    details_json: Optional[str]=None
    timestamp: Optional[str]=None

    class Config:
        from_attributes = True



class PutOperativeAssignmentsAssignmentId(BaseModel):
    assignment_id: int = Field(...)
    operative_id: int = Field(...)
    role_in_mission: Optional[str]=None
    performance_score: Optional[int]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    username: Optional[str]=None
    password_hash: Optional[str]=None
    user_role: Optional[str]=None
    last_login: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    username: Optional[str]=None
    password_hash: Optional[str]=None
    user_role: Optional[str]=None
    last_login: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTargets(BaseModel):
    target_name: Optional[str]=None
    difficulty: Optional[str]=None
    reward_value: Optional[int]=None
    baseline_probability: Optional[Any]=None
    background_notes: Optional[str]=None
    manager_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTargetsId(BaseModel):
    id: int = Field(...)
    target_name: Optional[str]=None
    difficulty: Optional[str]=None
    reward_value: Optional[int]=None
    baseline_probability: Optional[Any]=None
    background_notes: Optional[str]=None
    manager_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostOperatives(BaseModel):
    code_name: Optional[str]=None
    skill_level: Optional[int]=None
    stealth_score: Optional[int]=None
    success_rate: Optional[Any]=None
    performance_rating: Optional[str]=None
    is_available: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutOperativesId(BaseModel):
    id: int = Field(...)
    code_name: Optional[str]=None
    skill_level: Optional[int]=None
    stealth_score: Optional[int]=None
    success_rate: Optional[Any]=None
    performance_rating: Optional[str]=None
    is_available: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetOperativeAssignmentsAssignmentIdQueryParams(BaseModel):
    """Query parameter validation for get_operative_assignments_assignment_id"""
    assignment_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteAuditLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_audit_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAssignmentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_assignments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAssignmentsIdQueryParams(BaseModel):
    """Query parameter validation for get_assignments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTargetsIdQueryParams(BaseModel):
    """Query parameter validation for get_targets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOperativesIdQueryParams(BaseModel):
    """Query parameter validation for get_operatives_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOperativesIdQueryParams(BaseModel):
    """Query parameter validation for delete_operatives_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOperativeAssignmentsAssignmentIdQueryParams(BaseModel):
    """Query parameter validation for delete_operative_assignments_assignment_id"""
    assignment_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteTargetsIdQueryParams(BaseModel):
    """Query parameter validation for delete_targets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAuditLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_audit_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
