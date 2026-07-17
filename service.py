from sqlalchemy.orm import Session
from fastapi import HTTPException
from sqlalchemy.exc import SQLAlchemyError

import models
import schemas


# ===========================
# Create Warehouse
# ===========================

def create_warehouse(db: Session, warehouse: schemas.WarehouseCreate):

    new_warehouse = models.Warehouse(**warehouse.model_dump())

    try:
        db.add(new_warehouse)
        db.commit()
        db.refresh(new_warehouse)
        return new_warehouse

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Create warehouse failed"
        )


# ===========================
# Get Warehouse Detail
# ===========================

def get_warehouse(db: Session, warehouse_id: int):

    warehouse = db.query(models.Warehouse).filter(
        models.Warehouse.id == warehouse_id
    ).first()

    if warehouse is None:
        raise HTTPException(
            status_code=404,
            detail="Warehouse not found"
        )

    return warehouse


# ===========================
# Update Package
# ===========================

def update_package(
        db: Session,
        package_id: int,
        package_data: schemas.PackageUpdate
):

    package = db.query(models.Package).filter(
        models.Package.id == package_id
    ).first()

    if package is None:
        raise HTTPException(
            status_code=404,
            detail="Package not found"
        )

    update_data = package_data.model_dump(
        exclude_unset=True
    )

    try:

        for key, value in update_data.items():
            setattr(package, key, value)

        db.commit()
        db.refresh(package)

        return package

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Update failed"
        )


# ===========================
# Delete Waybill
# ===========================

def delete_waybill(
        db: Session,
        waybill_id: int
):

    waybill = db.query(models.Waybill).filter(
        models.Waybill.id == waybill_id
    ).first()

    if waybill is None:
        raise HTTPException(
            status_code=404,
            detail="Waybill not found"
        )

    try:

        db.delete(waybill)
        db.commit()

        return {
            "message": "Delete successfully"
        }

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Delete failed"
        )