from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class ServiceProviders(BaseModel):
    name: Optional[str]=None
    contact_email: Optional[str]=None
    contact_phone: Optional[str]=None


class ReadServiceProviders(BaseModel):
    name: Optional[str]=None
    contact_email: Optional[str]=None
    contact_phone: Optional[str]=None
    class Config:
        from_attributes = True


class Clients(BaseModel):
    name: Optional[str]=None
    contact_email: Optional[str]=None
    contact_phone: Optional[str]=None


class ReadClients(BaseModel):
    name: Optional[str]=None
    contact_email: Optional[str]=None
    contact_phone: Optional[str]=None
    class Config:
        from_attributes = True


class Services(BaseModel):
    name: Optional[str]=None
    duration_minutes: Optional[int]=None
    cost: Optional[float]=None


class ReadServices(BaseModel):
    name: Optional[str]=None
    duration_minutes: Optional[int]=None
    cost: Optional[float]=None
    class Config:
        from_attributes = True


class Appointments(BaseModel):
    client_id: Optional[int]=None
    provider_id: Optional[int]=None
    service_id: Optional[int]=None
    appointment_date: Optional[datetime.date]=None
    appointment_time: Optional[datetime.time]=None
    status: Optional[str]=None


class ReadAppointments(BaseModel):
    client_id: Optional[int]=None
    provider_id: Optional[int]=None
    service_id: Optional[int]=None
    appointment_date: Optional[datetime.date]=None
    appointment_time: Optional[datetime.time]=None
    status: Optional[str]=None
    class Config:
        from_attributes = True


class Availability(BaseModel):
    provider_id: Optional[int]=None
    day_of_week: Optional[str]=None
    start_time: Optional[datetime.time]=None
    end_time: Optional[datetime.time]=None


class ReadAvailability(BaseModel):
    provider_id: Optional[int]=None
    day_of_week: Optional[str]=None
    start_time: Optional[datetime.time]=None
    end_time: Optional[datetime.time]=None
    class Config:
        from_attributes = True




class PutServiceProvidersProviderId(BaseModel):
    provider_id: Optional[int]=None
    name: Optional[str]=None
    contact_email: Optional[str]=None
    contact_phone: Optional[str]=None

    class Config:
        from_attributes = True



class PutClientsClientId(BaseModel):
    client_id: Optional[int]=None
    name: Optional[str]=None
    contact_email: Optional[str]=None
    contact_phone: Optional[str]=None

    class Config:
        from_attributes = True



class PutAppointmentsAppointmentId(BaseModel):
    appointment_id: Optional[int]=None
    client_id: Optional[int]=None
    provider_id: Optional[int]=None
    service_id: Optional[int]=None
    appointment_date: Optional[Any]=None
    appointment_time: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PostServiceProviders(BaseModel):
    name: Optional[str]=None
    contact_email: Optional[str]=None
    contact_phone: Optional[str]=None

    class Config:
        from_attributes = True



class PutServicesServiceId(BaseModel):
    service_id: Optional[int]=None
    name: Optional[str]=None
    duration_minutes: Optional[int]=None
    cost: Optional[str]=None

    class Config:
        from_attributes = True



class PostClients(BaseModel):
    name: Optional[str]=None
    contact_email: Optional[str]=None
    contact_phone: Optional[str]=None

    class Config:
        from_attributes = True



class PostServices(BaseModel):
    name: Optional[str]=None
    duration_minutes: Optional[int]=None
    cost: Optional[str]=None

    class Config:
        from_attributes = True



class PostAppointments(BaseModel):
    client_id: Optional[int]=None
    provider_id: Optional[int]=None
    service_id: Optional[int]=None
    appointment_date: Optional[Any]=None
    appointment_time: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutAvailabilityAvailabilityId(BaseModel):
    availability_id: Optional[int]=None
    provider_id: Optional[int]=None
    day_of_week: Optional[str]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None

    class Config:
        from_attributes = True



class PostAvailability(BaseModel):
    provider_id: Optional[int]=None
    day_of_week: Optional[str]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetServiceProvidersProviderIdQueryParams(BaseModel):
    """Query parameter validation for get_service_providers_provider_id"""
    provider_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetServicesServiceIdQueryParams(BaseModel):
    """Query parameter validation for get_services_service_id"""
    service_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteServiceProvidersProviderIdQueryParams(BaseModel):
    """Query parameter validation for delete_service_providers_provider_id"""
    provider_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetClientsClientIdQueryParams(BaseModel):
    """Query parameter validation for get_clients_client_id"""
    client_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteClientsClientIdQueryParams(BaseModel):
    """Query parameter validation for delete_clients_client_id"""
    client_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteServicesServiceIdQueryParams(BaseModel):
    """Query parameter validation for delete_services_service_id"""
    service_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteAppointmentsAppointmentIdQueryParams(BaseModel):
    """Query parameter validation for delete_appointments_appointment_id"""
    appointment_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetAppointmentsAppointmentIdQueryParams(BaseModel):
    """Query parameter validation for get_appointments_appointment_id"""
    appointment_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteAvailabilityAvailabilityIdQueryParams(BaseModel):
    """Query parameter validation for delete_availability_availability_id"""
    availability_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetAvailabilityAvailabilityIdQueryParams(BaseModel):
    """Query parameter validation for get_availability_availability_id"""
    availability_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True
