from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from . import db, crud, models, schemas, auth, deps, utils
from fastapi.responses import FileResponse
from jinja2 import Environment, FileSystemLoader
import os

app = FastAPI(title='Komar7 - Starter')

@app.on_event('startup')
def on_startup():
    models.Base.metadata.create_all(bind=db.engine)

@app.post('/api/auth/register', response_model=schemas.UserOut)
def register(u: schemas.UserCreate, d: Session = Depends(db.get_db)):
    existing = crud.get_user_by_username(d, u.username)
    if existing:
        raise HTTPException(status_code=400, detail='Username already exists')
    user = crud.create_user(d, u.username, u.password, is_admin=u.is_admin)
    return user

@app.post('/api/auth/token', response_model=schemas.Token)
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), d: Session = Depends(db.get_db)):
    user = crud.authenticate_user(d, form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=401, detail='Incorrect username or password')
    access_token = auth.create_access_token({'sub': user.username, 'is_admin': user.is_admin})
    crud.create_audit(d, user.id, 'login', f'User {user.username} logged in')
    # include role in response by returning custom dict; Pydantic Token expects access_token/token_type
    return {'access_token': access_token, 'token_type': 'bearer'}

@app.post('/api/assets', response_model=schemas.AssetOut)
def api_create_asset(a: schemas.AssetCreate, current=Depends(deps.get_current_user), d: Session = Depends(db.get_db)):
    asset = crud.create_asset(d, a)
    crud.create_audit(d, current.id, 'create_asset', f'Created asset {asset.target}')
    return asset

@app.get('/api/assets', response_model=list[schemas.AssetOut])
def api_list_assets(skip: int = 0, limit: int = 100, current=Depends(deps.get_current_user), d: Session = Depends(db.get_db)):
    return crud.list_assets(d, skip, limit)

@app.post('/api/scans', response_model=schemas.ScanOut)
def api_create_scan(s: schemas.ScanCreate, current=Depends(deps.get_current_user), d: Session = Depends(db.get_db)):
    scan = crud.create_scan(d, s, user_id=current.id)
    crud.create_audit(d, current.id, 'create_scan', f'Created scan {scan.id} target={scan.target}')
    return scan

@app.get('/api/scans', response_model=list[schemas.ScanOut])
def api_list_scans(skip: int=0, limit: int=100, current=Depends(deps.get_current_user), d: Session = Depends(db.get_db)):
    return crud.list_scans(d, skip, limit)

@app.get('/api/scans/{scan_id}', response_model=schemas.ScanOut)
def api_get_scan(scan_id: int, current=Depends(deps.get_current_user), d: Session = Depends(db.get_db)):
    s = crud.get_scan(d, scan_id)
    if not s:
        raise HTTPException(status_code=404, detail='Scan not found')
    return s

@app.get('/api/scans/{scan_id}/findings', response_model=list[schemas.FindingOut])
def api_get_findings(scan_id: int, current=Depends(deps.get_current_user), d: Session = Depends(db.get_db)):
    return crud.list_findings_for_scan(d, scan_id)

@app.get('/api/scans/{scan_id}/report')
def api_download_report(scan_id: int, current=Depends(deps.get_current_user), d: Session = Depends(db.get_db)):
    scan = crud.get_scan(d, scan_id)
    if not scan:
        raise HTTPException(status_code=404, detail='Scan not found')
    findings = crud.list_findings_for_scan(d, scan_id)
    env = Environment(loader=FileSystemLoader(os.path.join(os.path.dirname(__file__), 'templates')))
    tpl = env.get_template('report.html')
    html = tpl.render(scan=scan, findings=findings)
    from weasyprint import HTML
    out_path = f'/tmp/scan_report_{scan_id}.pdf'
    HTML(string=html).write_pdf(out_path)
    return FileResponse(out_path, media_type='application/pdf', filename=f'scan_report_{scan_id}.pdf')

@app.get('/api/audits', response_model=list[schemas.AuditOut])
def api_list_audits(skip: int=0, limit: int=100, current=Depends(deps.get_current_user), d: Session = Depends(db.get_db)):
    return crud.list_audits(d, skip, limit)
