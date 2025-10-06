import sqlalchemy
from sqlalchemy import Table, Column, Integer, String, Float, Boolean, DateTime, JSON, MetaData
from sqlalchemy.sql import func
from databases import Database
from ..config import settings

metadata = MetaData()

transcriptions = Table(
    "transcriptions",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("filename", String, nullable=False),
    Column("transcript", String, nullable=False),
    Column("language", String, nullable=True),
    Column("sentiment_label", String, nullable=True),
    Column("sentiment_score", Float, nullable=True),
    Column("keywords", String, nullable=True),  # comma separated
    Column("escalate", Boolean, default=False),
    Column("created_at", DateTime, server_default=func.now())
)

database = Database(settings.db_url)
engine = sqlalchemy.create_engine(str(settings.db_url).replace("+aiosqlite",""), connect_args={"check_same_thread": False})
