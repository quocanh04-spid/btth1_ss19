from pydantic import BaseModel
from typing import List, Optional


# ---------------- Warehouse ----------------

class WarehouseCreate(BaseModel):
    warehouse_name: str
    location: str


class PackageResponse(BaseModel):
    id: int
    package_code: str
    weight: float

    class Config:
        from_attributes = True


class WarehouseDetailResponse(BaseModel):
    id: int
    warehouse_name: str
    location: str
    packages: List[PackageResponse] = []

    class Config:
        from_attributes = True


# ---------------- Package ----------------

class PackageUpdate(BaseModel):
    package_code: Optional[str] = None
    weight: Optional[float] = None
    warehouse_id: Optional[int] = None


# ---------------- Waybill ----------------

class WaybillResponse(BaseModel):
    id: int
    tracking_number: str
    shipping_status: str

    class Config:
        from_attributes = True