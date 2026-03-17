

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-0b26ff15298646468db9388b77dc2db2-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzM3NDA1MzAsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNmYjJjLTdlMDEtN2UzOC1hMWMyLTVkMDk2ODJhYWRmMiJdfSwicnciOnsibnMiOlsiMDE5Y2ZiMmMtN2UwMS03ZTM4LWExYzItNWQwOTY4MmFhZGYyIl19fSwicmlkIjoiNDUzOGQ3YmMtMDVhMS00ZmZiLWE5ZGEtODFhODkwZTU2NWE1In0.afPdV8sYzYy_zaEVUfhpwNJ7m8tKgWUiOsGERGQYk8DNhVhBH-Zhx8_enATknive-S213SzK376b5cJiljbWBw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

