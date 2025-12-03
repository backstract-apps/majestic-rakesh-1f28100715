from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_audit_logs(db: Session):

    query = db.query(models.AuditLogs)

    audit_logs_all = query.all()
    audit_logs_all = (
        [new_data.to_dict() for new_data in audit_logs_all]
        if audit_logs_all
        else audit_logs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_all": audit_logs_all},
    }
    return res


async def post_audit_logs(db: Session, raw_data: schemas.PostAuditLogs):
    user_id: int = raw_data.user_id
    action_type: str = raw_data.action_type
    details_json: str = raw_data.details_json
    timestamp: str = raw_data.timestamp

    record_to_be_added = {
        "user_id": user_id,
        "timestamp": timestamp,
        "action_type": action_type,
        "details_json": details_json,
    }
    new_audit_logs = models.AuditLogs(**record_to_be_added)
    db.add(new_audit_logs)
    db.commit()
    db.refresh(new_audit_logs)
    audit_logs_inserted_record = new_audit_logs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_inserted_record": audit_logs_inserted_record},
    }
    return res


async def get_operative_assignments_assignment_id(db: Session, assignment_id: int):

    query = db.query(models.OperativeAssignments)
    query = query.filter(
        and_(models.OperativeAssignments.assignment_id == assignment_id)
    )

    operative_assignments_one = query.first()

    operative_assignments_one = (
        (
            operative_assignments_one.to_dict()
            if hasattr(operative_assignments_one, "to_dict")
            else vars(operative_assignments_one)
        )
        if operative_assignments_one
        else operative_assignments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"operative_assignments_one": operative_assignments_one},
    }
    return res


async def delete_audit_logs_id(db: Session, id: int):

    query = db.query(models.AuditLogs)
    query = query.filter(and_(models.AuditLogs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        audit_logs_deleted = record_to_delete.to_dict()
    else:
        audit_logs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_deleted": audit_logs_deleted},
    }
    return res


async def delete_assignments_id(db: Session, id: int):

    query = db.query(models.Assignments)
    query = query.filter(and_(models.Assignments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        assignments_deleted = record_to_delete.to_dict()
    else:
        assignments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assignments_deleted": assignments_deleted},
    }
    return res


async def get_assignments_id(db: Session, id: int):

    query = db.query(models.Assignments)
    query = query.filter(and_(models.Assignments.id == id))

    assignments_one = query.first()

    assignments_one = (
        (
            assignments_one.to_dict()
            if hasattr(assignments_one, "to_dict")
            else vars(assignments_one)
        )
        if assignments_one
        else assignments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assignments_one": assignments_one},
    }
    return res


async def post_assignments(db: Session, raw_data: schemas.PostAssignments):
    target_id: int = raw_data.target_id
    manager_id: int = raw_data.manager_id
    status: str = raw_data.status
    start_time: str = convert_to_datetime(raw_data.start_time)
    actual_completion: str = raw_data.actual_completion
    final_success_rate: float = raw_data.final_success_rate
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "status": status,
        "target_id": target_id,
        "created_at": created_at,
        "manager_id": manager_id,
        "start_time": start_time,
        "actual_completion": actual_completion,
        "final_success_rate": final_success_rate,
    }
    new_assignments = models.Assignments(**record_to_be_added)
    db.add(new_assignments)
    db.commit()
    db.refresh(new_assignments)
    assignments_inserted_record = new_assignments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assignments_inserted_record": assignments_inserted_record},
    }
    return res


async def put_assignments_id(db: Session, raw_data: schemas.PutAssignmentsId):
    id: int = raw_data.id
    target_id: int = raw_data.target_id
    manager_id: int = raw_data.manager_id
    status: str = raw_data.status
    start_time: str = convert_to_datetime(raw_data.start_time)
    actual_completion: str = raw_data.actual_completion
    final_success_rate: float = raw_data.final_success_rate
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Assignments)
    query = query.filter(and_(models.Assignments.id == id))
    assignments_edited_record = query.first()

    if assignments_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "target_id": target_id,
            "created_at": created_at,
            "manager_id": manager_id,
            "start_time": start_time,
            "actual_completion": actual_completion,
            "final_success_rate": final_success_rate,
        }.items():
            setattr(assignments_edited_record, key, value)

        db.commit()
        db.refresh(assignments_edited_record)

        assignments_edited_record = (
            assignments_edited_record.to_dict()
            if hasattr(assignments_edited_record, "to_dict")
            else vars(assignments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assignments_edited_record": assignments_edited_record},
    }
    return res


async def post_operative_assignments(
    db: Session, raw_data: schemas.PostOperativeAssignments
):
    assignment_id: int = raw_data.assignment_id
    operative_id: int = raw_data.operative_id
    role_in_mission: str = raw_data.role_in_mission
    performance_score: int = raw_data.performance_score

    record_to_be_added = {
        "operative_id": operative_id,
        "assignment_id": assignment_id,
        "role_in_mission": role_in_mission,
        "performance_score": performance_score,
    }
    new_operative_assignments = models.OperativeAssignments(**record_to_be_added)
    db.add(new_operative_assignments)
    db.commit()
    db.refresh(new_operative_assignments)
    operative_assignments_inserted_record = new_operative_assignments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "operative_assignments_inserted_record": operative_assignments_inserted_record
        },
    }
    return res


async def put_audit_logs_id(db: Session, raw_data: schemas.PutAuditLogsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    action_type: str = raw_data.action_type
    details_json: str = raw_data.details_json
    timestamp: str = raw_data.timestamp

    query = db.query(models.AuditLogs)
    query = query.filter(and_(models.AuditLogs.id == id))
    audit_logs_edited_record = query.first()

    if audit_logs_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "timestamp": timestamp,
            "action_type": action_type,
            "details_json": details_json,
        }.items():
            setattr(audit_logs_edited_record, key, value)

        db.commit()
        db.refresh(audit_logs_edited_record)

        audit_logs_edited_record = (
            audit_logs_edited_record.to_dict()
            if hasattr(audit_logs_edited_record, "to_dict")
            else vars(audit_logs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_edited_record": audit_logs_edited_record},
    }
    return res


async def put_operative_assignments_assignment_id(
    db: Session, raw_data: schemas.PutOperativeAssignmentsAssignmentId
):
    assignment_id: int = raw_data.assignment_id
    operative_id: int = raw_data.operative_id
    role_in_mission: str = raw_data.role_in_mission
    performance_score: int = raw_data.performance_score

    query = db.query(models.OperativeAssignments)
    query = query.filter(
        and_(models.OperativeAssignments.assignment_id == assignment_id)
    )
    operative_assignments_edited_record = query.first()

    if operative_assignments_edited_record:
        for key, value in {
            "operative_id": operative_id,
            "assignment_id": assignment_id,
            "role_in_mission": role_in_mission,
            "performance_score": performance_score,
        }.items():
            setattr(operative_assignments_edited_record, key, value)

        db.commit()
        db.refresh(operative_assignments_edited_record)

        operative_assignments_edited_record = (
            operative_assignments_edited_record.to_dict()
            if hasattr(operative_assignments_edited_record, "to_dict")
            else vars(operative_assignments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "operative_assignments_edited_record": operative_assignments_edited_record
        },
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    username: str = raw_data.username
    password_hash: str = raw_data.password_hash
    user_role: str = raw_data.user_role
    last_login: str = raw_data.last_login
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "username": username,
        "is_active": is_active,
        "user_role": user_role,
        "created_at": created_at,
        "last_login": last_login,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    username: str = raw_data.username
    password_hash: str = raw_data.password_hash
    user_role: str = raw_data.user_role
    last_login: str = raw_data.last_login
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "username": username,
            "is_active": is_active,
            "user_role": user_role,
            "created_at": created_at,
            "last_login": last_login,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_targets_id(db: Session, id: int):

    query = db.query(models.Targets)
    query = query.filter(and_(models.Targets.id == id))

    targets_one = query.first()

    targets_one = (
        (
            targets_one.to_dict()
            if hasattr(targets_one, "to_dict")
            else vars(targets_one)
        )
        if targets_one
        else targets_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"targets_one": targets_one},
    }
    return res


async def post_targets(db: Session, raw_data: schemas.PostTargets):
    target_name: str = raw_data.target_name
    difficulty: str = raw_data.difficulty
    reward_value: int = raw_data.reward_value
    baseline_probability: float = raw_data.baseline_probability
    background_notes: str = raw_data.background_notes
    manager_id: int = raw_data.manager_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "created_at": created_at,
        "difficulty": difficulty,
        "manager_id": manager_id,
        "target_name": target_name,
        "reward_value": reward_value,
        "background_notes": background_notes,
        "baseline_probability": baseline_probability,
    }
    new_targets = models.Targets(**record_to_be_added)
    db.add(new_targets)
    db.commit()
    db.refresh(new_targets)
    targets_inserted_record = new_targets.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"targets_inserted_record": targets_inserted_record},
    }
    return res


async def put_targets_id(db: Session, raw_data: schemas.PutTargetsId):
    id: int = raw_data.id
    target_name: str = raw_data.target_name
    difficulty: str = raw_data.difficulty
    reward_value: int = raw_data.reward_value
    baseline_probability: float = raw_data.baseline_probability
    background_notes: str = raw_data.background_notes
    manager_id: int = raw_data.manager_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Targets)
    query = query.filter(and_(models.Targets.id == id))
    targets_edited_record = query.first()

    if targets_edited_record:
        for key, value in {
            "id": id,
            "created_at": created_at,
            "difficulty": difficulty,
            "manager_id": manager_id,
            "target_name": target_name,
            "reward_value": reward_value,
            "background_notes": background_notes,
            "baseline_probability": baseline_probability,
        }.items():
            setattr(targets_edited_record, key, value)

        db.commit()
        db.refresh(targets_edited_record)

        targets_edited_record = (
            targets_edited_record.to_dict()
            if hasattr(targets_edited_record, "to_dict")
            else vars(targets_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"targets_edited_record": targets_edited_record},
    }
    return res


async def get_operatives_id(db: Session, id: int):

    query = db.query(models.Operatives)
    query = query.filter(and_(models.Operatives.id == id))

    operatives_one = query.first()

    operatives_one = (
        (
            operatives_one.to_dict()
            if hasattr(operatives_one, "to_dict")
            else vars(operatives_one)
        )
        if operatives_one
        else operatives_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"operatives_one": operatives_one},
    }
    return res


async def post_operatives(db: Session, raw_data: schemas.PostOperatives):
    code_name: str = raw_data.code_name
    skill_level: int = raw_data.skill_level
    stealth_score: int = raw_data.stealth_score
    success_rate: float = raw_data.success_rate
    performance_rating: str = raw_data.performance_rating
    is_available: int = raw_data.is_available
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "code_name": code_name,
        "created_at": created_at,
        "skill_level": skill_level,
        "is_available": is_available,
        "success_rate": success_rate,
        "stealth_score": stealth_score,
        "performance_rating": performance_rating,
    }
    new_operatives = models.Operatives(**record_to_be_added)
    db.add(new_operatives)
    db.commit()
    db.refresh(new_operatives)
    operatives_inserted_record = new_operatives.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"operatives_inserted_record": operatives_inserted_record},
    }
    return res


async def delete_operatives_id(db: Session, id: int):

    query = db.query(models.Operatives)
    query = query.filter(and_(models.Operatives.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        operatives_deleted = record_to_delete.to_dict()
    else:
        operatives_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"operatives_deleted": operatives_deleted},
    }
    return res


async def get_assignments(db: Session):

    query = db.query(models.Assignments)

    assignments_all = query.all()
    assignments_all = (
        [new_data.to_dict() for new_data in assignments_all]
        if assignments_all
        else assignments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assignments_all": assignments_all},
    }
    return res


async def delete_operative_assignments_assignment_id(db: Session, assignment_id: int):

    query = db.query(models.OperativeAssignments)
    query = query.filter(
        and_(models.OperativeAssignments.assignment_id == assignment_id)
    )

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        operative_assignments_deleted = record_to_delete.to_dict()
    else:
        operative_assignments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"operative_assignments_deleted": operative_assignments_deleted},
    }
    return res


async def delete_targets_id(db: Session, id: int):

    query = db.query(models.Targets)
    query = query.filter(and_(models.Targets.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        targets_deleted = record_to_delete.to_dict()
    else:
        targets_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"targets_deleted": targets_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def put_operatives_id(db: Session, raw_data: schemas.PutOperativesId):
    id: int = raw_data.id
    code_name: str = raw_data.code_name
    skill_level: int = raw_data.skill_level
    stealth_score: int = raw_data.stealth_score
    success_rate: float = raw_data.success_rate
    performance_rating: str = raw_data.performance_rating
    is_available: int = raw_data.is_available
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Operatives)
    query = query.filter(and_(models.Operatives.id == id))
    operatives_edited_record = query.first()

    if operatives_edited_record:
        for key, value in {
            "id": id,
            "code_name": code_name,
            "created_at": created_at,
            "skill_level": skill_level,
            "is_available": is_available,
            "success_rate": success_rate,
            "stealth_score": stealth_score,
            "performance_rating": performance_rating,
        }.items():
            setattr(operatives_edited_record, key, value)

        db.commit()
        db.refresh(operatives_edited_record)

        operatives_edited_record = (
            operatives_edited_record.to_dict()
            if hasattr(operatives_edited_record, "to_dict")
            else vars(operatives_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"operatives_edited_record": operatives_edited_record},
    }
    return res


async def get_operative_assignments(db: Session):

    query = db.query(models.OperativeAssignments)

    operative_assignments_all = query.all()
    operative_assignments_all = (
        [new_data.to_dict() for new_data in operative_assignments_all]
        if operative_assignments_all
        else operative_assignments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"operative_assignments_all": operative_assignments_all},
    }
    return res


async def get_operatives(db: Session):

    query = db.query(models.Operatives)

    operatives_all = query.all()
    operatives_all = (
        [new_data.to_dict() for new_data in operatives_all]
        if operatives_all
        else operatives_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"operatives_all": operatives_all},
    }
    return res


async def get_targets(db: Session):

    query = db.query(models.Targets)

    targets_all = query.all()
    targets_all = (
        [new_data.to_dict() for new_data in targets_all] if targets_all else targets_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"targets_all": targets_all},
    }
    return res


async def get_audit_logs_id(db: Session, id: int):

    query = db.query(models.AuditLogs)
    query = query.filter(and_(models.AuditLogs.id == id))

    audit_logs_one = query.first()

    audit_logs_one = (
        (
            audit_logs_one.to_dict()
            if hasattr(audit_logs_one, "to_dict")
            else vars(audit_logs_one)
        )
        if audit_logs_one
        else audit_logs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_one": audit_logs_one},
    }
    return res
