from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .db import Base

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(150), unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_admin = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    audit_logs = relationship('AuditLog', back_populates='user')

class Asset(Base):
    __tablename__ = 'assets'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=True)
    target = Column(String(255), nullable=False)
    tags = Column(String(255), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class ScanJob(Base):
    __tablename__ = 'scan_jobs'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=True)
    target = Column(String(255), nullable=False)
    profile = Column(String(255), nullable=False)
    schedule = Column(String(255), nullable=True)
    status = Column(String(50), default='pending')
    created_by = Column(Integer, ForeignKey('users.id'))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    findings = relationship('Finding', back_populates='scan_job')

class Finding(Base):
    __tablename__ = 'findings'
    id = Column(Integer, primary_key=True, index=True)
    scan_job_id = Column(Integer, ForeignKey('scan_jobs.id'))
    host = Column(String(255))
    port = Column(Integer)
    service = Column(String(255))
    detail = Column(Text)
    severity = Column(String(50))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    scan_job = relationship('ScanJob', back_populates='findings')

class AuditLog(Base):
    __tablename__ = 'audit_logs'
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    action = Column(String(255))
    detail = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    user = relationship('User', back_populates='audit_logs')
