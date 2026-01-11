from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date
from .. import models, schemas
from ..database import get_db

router = APIRouter(prefix="/api/meters", tags=["meters"])


@router.get("", response_model=List[schemas.MeterResponse])
def get_meters(
    skip: int = 0,
    limit: int = 100,
    account_id: Optional[str] = Query(None, description="Filter by account_id"),
    db: Session = Depends(get_db)
):
    """Get all meters, optionally filtered by account_id"""
    query = db.query(models.Meter)
    if account_id:
        query = query.filter(models.Meter.account_id == account_id)
    meters = query.order_by(models.Meter.date.desc()).offset(skip).limit(limit).all()
    return meters


@router.get("/{meter_id}", response_model=schemas.MeterResponse)
def get_meter(meter_id: int, db: Session = Depends(get_db)):
    """Get a specific meter by ID"""
    meter = db.query(models.Meter).filter(models.Meter.id == meter_id).first()
    if meter is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Meter with id {meter_id} not found"
        )
    return meter


@router.get("/by-account/{account_id}", response_model=List[schemas.MeterResponse])
def get_meters_by_account(
    account_id: str,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Get all meters for a specific customer account_id"""
    meters = (
        db.query(models.Meter)
        .filter(models.Meter.account_id == account_id)
        .order_by(models.Meter.date.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )
    return meters


@router.post("", response_model=schemas.MeterResponse, status_code=status.HTTP_201_CREATED)
def create_meter(meter: schemas.MeterCreate, db: Session = Depends(get_db)):
    """Create a new meter record"""
    # Check if customer exists (logical relationship check)
    customer = db.query(models.Customer).filter(
        models.Customer.account_id == meter.account_id
    ).first()
    if not customer:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Customer with account_id {meter.account_id} not found"
        )
    
    # Check for duplicate date for same account_id
    existing_meter = db.query(models.Meter).filter(
        models.Meter.account_id == meter.account_id,
        models.Meter.date == meter.date
    ).first()
    if existing_meter:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Meter record for account_id {meter.account_id} on date {meter.date} already exists"
        )
    
    db_meter = models.Meter(**meter.dict())
    db.add(db_meter)
    db.commit()
    db.refresh(db_meter)
    return db_meter


@router.put("/{meter_id}", response_model=schemas.MeterResponse)
def update_meter(
    meter_id: int,
    meter_update: schemas.MeterUpdate,
    db: Session = Depends(get_db)
):
    """Update a meter record"""
    db_meter = db.query(models.Meter).filter(models.Meter.id == meter_id).first()
    if db_meter is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Meter with id {meter_id} not found"
        )
    
    # Check if account_id is being updated and if customer exists
    if meter_update.account_id and meter_update.account_id != db_meter.account_id:
        customer = db.query(models.Customer).filter(
            models.Customer.account_id == meter_update.account_id
        ).first()
        if not customer:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Customer with account_id {meter_update.account_id} not found"
            )
    
    # Check for duplicate date if date or account_id is being updated
    if meter_update.date or meter_update.account_id:
        check_account_id = meter_update.account_id or db_meter.account_id
        check_date = meter_update.date or db_meter.date
        existing_meter = db.query(models.Meter).filter(
            models.Meter.account_id == check_account_id,
            models.Meter.date == check_date,
            models.Meter.id != meter_id
        ).first()
        if existing_meter:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Meter record for account_id {check_account_id} on date {check_date} already exists"
            )
    
    # Update fields
    update_data = meter_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_meter, field, value)
    
    db.commit()
    db.refresh(db_meter)
    return db_meter


@router.delete("/{meter_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_meter(meter_id: int, db: Session = Depends(get_db)):
    """Delete a meter record"""
    db_meter = db.query(models.Meter).filter(models.Meter.id == meter_id).first()
    if db_meter is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Meter with id {meter_id} not found"
        )
    
    db.delete(db_meter)
    db.commit()
    return None
