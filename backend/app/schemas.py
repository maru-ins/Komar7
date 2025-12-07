from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class UserCreate(BaseModel):
    username: str
    password: str
    is_admin: Optional[bool] = False

class Token(BaseModel):
    access_token: str
    token_type: str

class UserOut(BaseModel):
    id: int
    username: str
    is_admin: bool
    class Config:
        orm_mode = True

class AssetCreate(BaseModel):
    name: Optional[str]
    target: str
    tags: Optional[str]

class AssetOut(AssetCreate):
    id: int
    created_at: datetime
    class Config:
        orm_mode = True

class ScanCreate(BaseModel):
    name: Optional[str]
    target: str
    profile: str
    schedule: Optional[str] = 'now'

class ScanOut(ScanCreate):
    id: int
    status: str
    created_at: datetime
    class Config:
        orm_mode = True

class FindingOut(BaseModel):
    id: int
    host: Optional[str]
    port: Optional[int]
    service: Optional[str]
    detail: Optional[str]
    severity: Optional[str]
    created_at: datetime
    class Config:
        orm_mode = True

class AuditOut(BaseModel):
    id: int
    user_id: int
    action: str
    detail: Optional[str]
    created_at: datetime
    class Config:
        orm_mode = True
