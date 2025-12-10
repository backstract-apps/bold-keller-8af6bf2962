from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.put('/service_providers/provider_id/')
async def put_service_providers_provider_id(raw_data: schemas.PutServiceProvidersProviderId, db: Session = Depends(get_db)):
    try:
        return await service.put_service_providers_provider_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/service_providers/')
async def get_service_providers(db: Session = Depends(get_db)):
    try:
        return await service.get_service_providers(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/service_providers/provider_id/')
async def get_service_providers_provider_id(query: schemas.GetServiceProvidersProviderIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.get_service_providers_provider_id(db, query.provider_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/clients/client_id/')
async def put_clients_client_id(raw_data: schemas.PutClientsClientId, db: Session = Depends(get_db)):
    try:
        return await service.put_clients_client_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/services/service_id/')
async def get_services_service_id(query: schemas.GetServicesServiceIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.get_services_service_id(db, query.service_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/appointments/appointment_id/')
async def put_appointments_appointment_id(raw_data: schemas.PutAppointmentsAppointmentId, db: Session = Depends(get_db)):
    try:
        return await service.put_appointments_appointment_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/service_providers/')
async def post_service_providers(raw_data: schemas.PostServiceProviders, db: Session = Depends(get_db)):
    try:
        return await service.post_service_providers(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/service_providers/provider_id/')
async def delete_service_providers_provider_id(query: schemas.DeleteServiceProvidersProviderIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.delete_service_providers_provider_id(db, query.provider_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/clients/')
async def get_clients(db: Session = Depends(get_db)):
    try:
        return await service.get_clients(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/clients/client_id/')
async def get_clients_client_id(query: schemas.GetClientsClientIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.get_clients_client_id(db, query.client_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/services/service_id/')
async def put_services_service_id(raw_data: schemas.PutServicesServiceId, db: Session = Depends(get_db)):
    try:
        return await service.put_services_service_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/clients/')
async def post_clients(raw_data: schemas.PostClients, db: Session = Depends(get_db)):
    try:
        return await service.post_clients(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/clients/client_id/')
async def delete_clients_client_id(query: schemas.DeleteClientsClientIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.delete_clients_client_id(db, query.client_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/services/service_id/')
async def delete_services_service_id(query: schemas.DeleteServicesServiceIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.delete_services_service_id(db, query.service_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/services/')
async def get_services(db: Session = Depends(get_db)):
    try:
        return await service.get_services(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/services/')
async def post_services(raw_data: schemas.PostServices, db: Session = Depends(get_db)):
    try:
        return await service.post_services(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/appointments/')
async def post_appointments(raw_data: schemas.PostAppointments, db: Session = Depends(get_db)):
    try:
        return await service.post_appointments(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/availability/')
async def get_availability(db: Session = Depends(get_db)):
    try:
        return await service.get_availability(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/appointments/')
async def get_appointments(db: Session = Depends(get_db)):
    try:
        return await service.get_appointments(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/appointments/appointment_id/')
async def delete_appointments_appointment_id(query: schemas.DeleteAppointmentsAppointmentIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.delete_appointments_appointment_id(db, query.appointment_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/appointments/appointment_id/')
async def get_appointments_appointment_id(query: schemas.GetAppointmentsAppointmentIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.get_appointments_appointment_id(db, query.appointment_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/availability/availability_id/')
async def put_availability_availability_id(raw_data: schemas.PutAvailabilityAvailabilityId, db: Session = Depends(get_db)):
    try:
        return await service.put_availability_availability_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/availability/')
async def post_availability(raw_data: schemas.PostAvailability, db: Session = Depends(get_db)):
    try:
        return await service.post_availability(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/availability/availability_id/')
async def delete_availability_availability_id(query: schemas.DeleteAvailabilityAvailabilityIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.delete_availability_availability_id(db, query.availability_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/availability/availability_id/')
async def get_availability_availability_id(query: schemas.GetAvailabilityAvailabilityIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.get_availability_availability_id(db, query.availability_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

