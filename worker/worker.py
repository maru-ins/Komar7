# import os
# import time
# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker
# from backend_app_models_import_hint import dummy  # placeholder removed at runtime
# # Instead import models via path hack below

# # set DB url same as backend
# DATABASE_URL = os.getenv('DATABASE_URL', 'postgresql://komar:komarpass@db:5432/komar7')

# # If you mount backend/app to worker container at /worker/app, adjust PYTHONPATH
# import sys
# sys.path.append('/worker')         # for worker files
# sys.path.append('/worker/app')     # to import backend app models

# from app.db import engine, SessionLocal
# from app.models import ScanJob, Finding
# from app.utils import run_nmap_scan, heuristics_to_severity

# SessionLocal = sessionmaker(bind=engine, future=True)

# def process_scan(scan, db):
#     print('Processing scan', scan.id, scan.target)
#     scan.status = 'running'
#     db.add(scan)
#     db.commit()
#     results = run_nmap_scan(scan.target)
#     for r in results:
#         severity = heuristics_to_severity(r.get('service'), r.get('detail'))
#         f = Finding(scan_job_id=scan.id, host=r.get('host'), port=r.get('port'), service=r.get('service'), detail=r.get('detail'), severity=severity)
#         db.add(f)
#     scan.status = 'done'
#     db.add(scan)
#     db.commit()
#     print('Scan done', scan.id)

# if __name__ == '__main__':
#     print('Worker started')
#     while True:
#         try:
#             db = SessionLocal()
#             pending = db.query(ScanJob).filter(ScanJob.status == 'pending').all()
#             for s in pending:
#                 process_scan(s, db)
#             db.close()
#         except Exception as e:
#             print('Worker error:', e)
#         time.sleep(5)


from scanners.nmap_scanner import run_nmap

def main():
    target = "127.0.0.1"
    result = run_nmap(target)
    print(result)

if __name__ == "__main__":
    main()
