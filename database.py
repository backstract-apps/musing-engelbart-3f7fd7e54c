

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-0425e066128f46db993b1c6c4b13a458-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODE1MjE5NDEsInAiOnsicm9hIjp7Im5zIjpbIjAxOWVjYWZiLTdhMDEtN2ZlZi05MjdhLTAxNTNkZTk4NWRhMSJdfSwicnciOnsibnMiOlsiMDE5ZWNhZmItN2EwMS03ZmVmLTkyN2EtMDE1M2RlOTg1ZGExIl19fSwicmlkIjoiN2UyNGY4YzEtMTIwZS00MmRiLTgyOGItZDI0OGFmOWIyMDVkIn0.IueO4G-CF6VlUlGJR74LKyX9b41jsqTpwh0_tjBoOXPoeyFmr-12i5GKcXJv4qAjxoqrx8qnbk9qhWkglUGfDg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

