from fastapi import APIRouter, Depends
from pydantic import BaseModel, field_validator, Field
from fastapi_restful.cbv import cbv
from sqlalchemy.orm import Session
import models
from database import get_db
from routes.base import BaseAPI

router = APIRouter(prefix="/maps", tags=["maps"])

# Pydentic Schemas
class MapsBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=50)
    category: str = Field(..., min_length=3, max_length=50)
    inventory_number: str = Field(..., min_length=8, max_length=8)
    is_available: bool = Field(default=True)

class MapsCreate(MapsBase):
    @field_validator("inventory_number")
    def check_inventory_number_format(cls, value: str):
        if not value.startswith("HTL-"):
            raise ValueError("Inventory number must start with 'HTL-'")
        return value

class MapsResponse(MapsBase):
    id: int


@cbv(router)
class MapsAPI(BaseAPI):
    db: Session = Depends(get_db)
    @router.get("/", response_model=list[MapsResponse])
    def get_all_maps(self):
        return self.db.query(models.DBMaps).all()

    @router.get("/{map_id}", response_model=MapsResponse)
    def get_map_by_id(self, map_id: int):
        return self.get_or_404(self.db, models.DBMaps, map_id)

    @router.post("/", response_model=MapsResponse)
    def create_map(self, maps: MapsCreate):
        db_map = models.DBMaps(**maps.model_dump())
        self.db.add(db_map)
        self.db.commit()
        self.db.refresh(db_map)
        return db_map

    @router.delete("/{map_id}", response_model=MapsResponse)
    def delete_map(self, map_id: int):
        maps = self.get_or_404(self.db, models.DBMaps, map_id)
        self.db.delete(maps)
        self.db.commit()
        return maps
