from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session

import models
import schemas
import service

from database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Supply Chain API"
)


# ==========================
# Create Warehouse
# ==========================

@app.post(
    "/warehouses",
    status_code=status.HTTP_201_CREATED,
    response_model=schemas.WarehouseDetailResponse
)
def create_warehouse(
        warehouse: schemas.WarehouseCreate,
        db: Session = Depends(get_db)
):
    return service.create_warehouse(db, warehouse)


# ==========================
# Get Warehouse Detail
# ==========================

@app.get(
    "/warehouses/{warehouse_id}",
    response_model=schemas.WarehouseDetailResponse
)
def get_warehouse(
        warehouse_id: int,
        db: Session = Depends(get_db)
):
    return service.get_warehouse(db, warehouse_id)


# ==========================
# Update Package
# ==========================

@app.patch("/packages/{package_id}")
def update_package(
        package_id: int,
        package: schemas.PackageUpdate,
        db: Session = Depends(get_db)
):
    return service.update_package(
        db,
        package_id,
        package
    )


# ==========================
# Delete Waybill
# ==========================

@app.delete("/waybills/{waybill_id}")
def delete_waybill(
        waybill_id: int,
        db: Session = Depends(get_db)
):
    return service.delete_waybill(
        db,
        waybill_id
    )