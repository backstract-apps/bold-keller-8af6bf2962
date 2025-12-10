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


async def put_service_providers_provider_id(
    db: Session, raw_data: schemas.PutServiceProvidersProviderId
):
    provider_id: int = raw_data.provider_id
    name: str = raw_data.name
    contact_email: str = raw_data.contact_email
    contact_phone: str = raw_data.contact_phone

    query = db.query(models.ServiceProviders)
    query = query.filter(and_(models.ServiceProviders.provider_id == provider_id))
    service_providers_edited_record = query.first()

    if service_providers_edited_record:
        for key, value in {
            "name": name,
            "provider_id": provider_id,
            "contact_email": contact_email,
            "contact_phone": contact_phone,
        }.items():
            setattr(service_providers_edited_record, key, value)

        db.commit()
        db.refresh(service_providers_edited_record)

        service_providers_edited_record = (
            service_providers_edited_record.to_dict()
            if hasattr(service_providers_edited_record, "to_dict")
            else vars(service_providers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"service_providers_edited_record": service_providers_edited_record},
    }
    return res


async def get_service_providers(db: Session):

    query = db.query(models.ServiceProviders)

    service_providers_all = query.all()
    service_providers_all = (
        [new_data.to_dict() for new_data in service_providers_all]
        if service_providers_all
        else service_providers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"service_providers_all": service_providers_all},
    }
    return res


async def get_service_providers_provider_id(db: Session, provider_id: int):

    query = db.query(models.ServiceProviders)
    query = query.filter(and_(models.ServiceProviders.provider_id == provider_id))

    service_providers_one = query.first()

    service_providers_one = (
        (
            service_providers_one.to_dict()
            if hasattr(service_providers_one, "to_dict")
            else vars(service_providers_one)
        )
        if service_providers_one
        else service_providers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"service_providers_one": service_providers_one},
    }
    return res


async def put_clients_client_id(db: Session, raw_data: schemas.PutClientsClientId):
    client_id: int = raw_data.client_id
    name: str = raw_data.name
    contact_email: str = raw_data.contact_email
    contact_phone: str = raw_data.contact_phone

    query = db.query(models.Clients)
    query = query.filter(and_(models.Clients.client_id == client_id))
    clients_edited_record = query.first()

    if clients_edited_record:
        for key, value in {
            "name": name,
            "client_id": client_id,
            "contact_email": contact_email,
            "contact_phone": contact_phone,
        }.items():
            setattr(clients_edited_record, key, value)

        db.commit()
        db.refresh(clients_edited_record)

        clients_edited_record = (
            clients_edited_record.to_dict()
            if hasattr(clients_edited_record, "to_dict")
            else vars(clients_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_edited_record": clients_edited_record},
    }
    return res


async def get_services_service_id(db: Session, service_id: int):

    query = db.query(models.Services)
    query = query.filter(and_(models.Services.service_id == service_id))

    services_one = query.first()

    services_one = (
        (
            services_one.to_dict()
            if hasattr(services_one, "to_dict")
            else vars(services_one)
        )
        if services_one
        else services_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"services_one": services_one},
    }
    return res


async def put_appointments_appointment_id(
    db: Session, raw_data: schemas.PutAppointmentsAppointmentId
):
    appointment_id: int = raw_data.appointment_id
    client_id: int = raw_data.client_id
    provider_id: int = raw_data.provider_id
    service_id: int = raw_data.service_id
    appointment_date: datetime.date = convert_to_datetime(raw_data.appointment_date)
    appointment_time: str = convert_to_datetime(raw_data.appointment_time)
    status: str = raw_data.status

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.appointment_id == appointment_id))
    appointments_edited_record = query.first()

    if appointments_edited_record:
        for key, value in {
            "status": status,
            "client_id": client_id,
            "service_id": service_id,
            "provider_id": provider_id,
            "appointment_id": appointment_id,
            "appointment_date": appointment_date,
            "appointment_time": appointment_time,
        }.items():
            setattr(appointments_edited_record, key, value)

        db.commit()
        db.refresh(appointments_edited_record)

        appointments_edited_record = (
            appointments_edited_record.to_dict()
            if hasattr(appointments_edited_record, "to_dict")
            else vars(appointments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_edited_record": appointments_edited_record},
    }
    return res


async def post_service_providers(db: Session, raw_data: schemas.PostServiceProviders):
    name: str = raw_data.name
    contact_email: str = raw_data.contact_email
    contact_phone: str = raw_data.contact_phone

    record_to_be_added = {
        "name": name,
        "contact_email": contact_email,
        "contact_phone": contact_phone,
    }
    new_service_providers = models.ServiceProviders(**record_to_be_added)
    db.add(new_service_providers)
    db.commit()
    db.refresh(new_service_providers)
    service_providers_inserted_record = new_service_providers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "service_providers_inserted_record": service_providers_inserted_record
        },
    }
    return res


async def delete_service_providers_provider_id(db: Session, provider_id: int):

    query = db.query(models.ServiceProviders)
    query = query.filter(and_(models.ServiceProviders.provider_id == provider_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        service_providers_deleted = record_to_delete.to_dict()
    else:
        service_providers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"service_providers_deleted": service_providers_deleted},
    }
    return res


async def get_clients(db: Session):

    query = db.query(models.Clients)

    clients_all = query.all()
    clients_all = (
        [new_data.to_dict() for new_data in clients_all] if clients_all else clients_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_all": clients_all},
    }
    return res


async def get_clients_client_id(db: Session, client_id: int):

    query = db.query(models.Clients)
    query = query.filter(and_(models.Clients.client_id == client_id))

    clients_one = query.first()

    clients_one = (
        (
            clients_one.to_dict()
            if hasattr(clients_one, "to_dict")
            else vars(clients_one)
        )
        if clients_one
        else clients_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_one": clients_one},
    }
    return res


async def put_services_service_id(db: Session, raw_data: schemas.PutServicesServiceId):
    service_id: int = raw_data.service_id
    name: str = raw_data.name
    duration_minutes: int = raw_data.duration_minutes
    cost: str = raw_data.cost

    query = db.query(models.Services)
    query = query.filter(and_(models.Services.service_id == service_id))
    services_edited_record = query.first()

    if services_edited_record:
        for key, value in {
            "cost": cost,
            "name": name,
            "service_id": service_id,
            "duration_minutes": duration_minutes,
        }.items():
            setattr(services_edited_record, key, value)

        db.commit()
        db.refresh(services_edited_record)

        services_edited_record = (
            services_edited_record.to_dict()
            if hasattr(services_edited_record, "to_dict")
            else vars(services_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"services_edited_record": services_edited_record},
    }
    return res


async def post_clients(db: Session, raw_data: schemas.PostClients):
    name: str = raw_data.name
    contact_email: str = raw_data.contact_email
    contact_phone: str = raw_data.contact_phone

    record_to_be_added = {
        "name": name,
        "contact_email": contact_email,
        "contact_phone": contact_phone,
    }
    new_clients = models.Clients(**record_to_be_added)
    db.add(new_clients)
    db.commit()
    db.refresh(new_clients)
    clients_inserted_record = new_clients.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_inserted_record": clients_inserted_record},
    }
    return res


async def delete_clients_client_id(db: Session, client_id: int):

    query = db.query(models.Clients)
    query = query.filter(and_(models.Clients.client_id == client_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        clients_deleted = record_to_delete.to_dict()
    else:
        clients_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_deleted": clients_deleted},
    }
    return res


async def delete_services_service_id(db: Session, service_id: int):

    query = db.query(models.Services)
    query = query.filter(and_(models.Services.service_id == service_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        services_deleted = record_to_delete.to_dict()
    else:
        services_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"services_deleted": services_deleted},
    }
    return res


async def get_services(db: Session):

    query = db.query(models.Services)

    services_all = query.all()
    services_all = (
        [new_data.to_dict() for new_data in services_all]
        if services_all
        else services_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"services_all": services_all},
    }
    return res


async def post_services(db: Session, raw_data: schemas.PostServices):
    name: str = raw_data.name
    duration_minutes: int = raw_data.duration_minutes
    cost: str = raw_data.cost

    record_to_be_added = {
        "cost": cost,
        "name": name,
        "duration_minutes": duration_minutes,
    }
    new_services = models.Services(**record_to_be_added)
    db.add(new_services)
    db.commit()
    db.refresh(new_services)
    services_inserted_record = new_services.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"services_inserted_record": services_inserted_record},
    }
    return res


async def post_appointments(db: Session, raw_data: schemas.PostAppointments):
    client_id: int = raw_data.client_id
    provider_id: int = raw_data.provider_id
    service_id: int = raw_data.service_id
    appointment_date: datetime.date = convert_to_datetime(raw_data.appointment_date)
    appointment_time: str = convert_to_datetime(raw_data.appointment_time)
    status: str = raw_data.status

    record_to_be_added = {
        "status": status,
        "client_id": client_id,
        "service_id": service_id,
        "provider_id": provider_id,
        "appointment_date": appointment_date,
        "appointment_time": appointment_time,
    }
    new_appointments = models.Appointments(**record_to_be_added)
    db.add(new_appointments)
    db.commit()
    db.refresh(new_appointments)
    appointments_inserted_record = new_appointments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_inserted_record": appointments_inserted_record},
    }
    return res


async def get_availability(db: Session):

    query = db.query(models.Availability)

    availability_all = query.all()
    availability_all = (
        [new_data.to_dict() for new_data in availability_all]
        if availability_all
        else availability_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"availability_all": availability_all},
    }
    return res


async def get_appointments(db: Session):

    query = db.query(models.Appointments)

    appointments_all = query.all()
    appointments_all = (
        [new_data.to_dict() for new_data in appointments_all]
        if appointments_all
        else appointments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_all": appointments_all},
    }
    return res


async def delete_appointments_appointment_id(db: Session, appointment_id: int):

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.appointment_id == appointment_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        appointments_deleted = record_to_delete.to_dict()
    else:
        appointments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_deleted": appointments_deleted},
    }
    return res


async def get_appointments_appointment_id(db: Session, appointment_id: int):

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.appointment_id == appointment_id))

    appointments_one = query.first()

    appointments_one = (
        (
            appointments_one.to_dict()
            if hasattr(appointments_one, "to_dict")
            else vars(appointments_one)
        )
        if appointments_one
        else appointments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_one": appointments_one},
    }
    return res


async def put_availability_availability_id(
    db: Session, raw_data: schemas.PutAvailabilityAvailabilityId
):
    availability_id: int = raw_data.availability_id
    provider_id: int = raw_data.provider_id
    day_of_week: str = raw_data.day_of_week
    start_time: str = convert_to_datetime(raw_data.start_time)
    end_time: str = convert_to_datetime(raw_data.end_time)

    query = db.query(models.Availability)
    query = query.filter(and_(models.Availability.availability_id == availability_id))
    availability_edited_record = query.first()

    if availability_edited_record:
        for key, value in {
            "end_time": end_time,
            "start_time": start_time,
            "day_of_week": day_of_week,
            "provider_id": provider_id,
            "availability_id": availability_id,
        }.items():
            setattr(availability_edited_record, key, value)

        db.commit()
        db.refresh(availability_edited_record)

        availability_edited_record = (
            availability_edited_record.to_dict()
            if hasattr(availability_edited_record, "to_dict")
            else vars(availability_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"availability_edited_record": availability_edited_record},
    }
    return res


async def post_availability(db: Session, raw_data: schemas.PostAvailability):
    provider_id: int = raw_data.provider_id
    day_of_week: str = raw_data.day_of_week
    start_time: str = convert_to_datetime(raw_data.start_time)
    end_time: str = convert_to_datetime(raw_data.end_time)

    record_to_be_added = {
        "end_time": end_time,
        "start_time": start_time,
        "day_of_week": day_of_week,
        "provider_id": provider_id,
    }
    new_availability = models.Availability(**record_to_be_added)
    db.add(new_availability)
    db.commit()
    db.refresh(new_availability)
    availability_inserted_record = new_availability.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"availability_inserted_record": availability_inserted_record},
    }
    return res


async def delete_availability_availability_id(db: Session, availability_id: int):

    query = db.query(models.Availability)
    query = query.filter(and_(models.Availability.availability_id == availability_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        availability_deleted = record_to_delete.to_dict()
    else:
        availability_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"availability_deleted": availability_deleted},
    }
    return res


async def get_availability_availability_id(db: Session, availability_id: int):

    query = db.query(models.Availability)
    query = query.filter(and_(models.Availability.availability_id == availability_id))

    availability_one = query.first()

    availability_one = (
        (
            availability_one.to_dict()
            if hasattr(availability_one, "to_dict")
            else vars(availability_one)
        )
        if availability_one
        else availability_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"availability_one": availability_one},
    }
    return res
