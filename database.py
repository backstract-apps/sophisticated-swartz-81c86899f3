

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-741eccd258984fdcb39ea35a288174f0-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzY5NTMzOTYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRiYWFjLWVmMDEtN2QwOC1hYjU3LTUzMzhjMWM2M2YxYiJdfSwicnciOnsibnMiOlsiMDE5ZGJhYWMtZWYwMS03ZDA4LWFiNTctNTMzOGMxYzYzZjFiIl19fSwicmlkIjoiM2Y0NTNmN2QtYzI3Zi00MmEyLTk4NjYtZjMxMjVmNTg5MWFjIn0.Wv2SoN4JsQ-RR8hmSEtF1lI4mmI6G-0vPq_hgeUU0T8wxSrNmCQdNxAuTUwcZ3t2iN344I_a1wb_X5f3RIj_Cg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

