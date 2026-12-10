from fastapi import APIRouter, Depends
from pydantic import BaseModel, field_validator, Field
from fastapi_restful.cbv import cbv
from sqlalchemy.orm import Session
import models
from database import get_db
from routes.base import BaseAPI

router = APIRouter(prefix="/health", tags=["health"])


@cbv(router)
class HealthAPI(BaseAPI):
    @router.get("/")
    def check_health(self):
        return 67

