from sqlalchemy.orm import Session
from . import models, schemas, auth

def create_user(db: Session, username: str, password: str, is_admin: bool=False):
    hashed = auth.get_password_hash(password)
    user = models.User(username=username, hashed_password=hashed, is_admin=is_admin)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def authenticate_user(db: Session, username: str, password: str):
    user = get_user_by_username(db, username)
    if not user:
        return None
    if not auth.verify_password(password, user.hashed_password):
        return None
    return user

def create_asset(db: Session, asset: schemas.AssetCreate):
    a = models.Asset(name=asset.name, target=asset.target, tags=asset.tags)
    db.add(a)
    db.commit()
    db.refresh(a)
    return a

def list_assets(db: Session, skip=0, limit=100):
    return db.query(models.Asset).offset(skip).limit(limit).all()

def create_scan(db: Session, scan: schemas.ScanCreate, user_id: int):
    s = models.ScanJob(name=scan.name, target=scan.target, profile=scan.profile, schedule=scan.schedule, created_by=user_id)
    db.add(s)
    db.commit()
    db.refresh(s)
    return s

def get_scan(db: Session, scan_id: int):
    return db.query(models.ScanJob).filter(models.ScanJob.id == scan_id).first()

def list_scans(db: Session, skip=0, limit=100):
    return db.query(models.ScanJob).order_by(models.ScanJob.created_at.desc()).offset(skip).limit(limit).all()

def create_finding(db: Session, scan_job_id: int, host: str, port: int, service: str, detail: str, severity: str):
    f = models.Finding(scan_job_id=scan_job_id, host=host, port=port, service=service, detail=detail, severity=severity)
    db.add(f)
    db.commit()
    db.refresh(f)
    return f

def list_findings_for_scan(db: Session, scan_job_id: int):
    return db.query(models.Finding).filter(models.Finding.scan_job_id == scan_job_id).all()

def create_audit(db: Session, user_id: int, action: str, detail: str = ''):
    a = models.AuditLog(user_id=user_id, action=action, detail=detail)
    db.add(a)
    db.commit()
    db.refresh(a)
    return a

def list_audits(db: Session, skip=0, limit=100):
    return db.query(models.AuditLog).order_by(models.AuditLog.created_at.desc()).offset(skip).limit(limit).all()
