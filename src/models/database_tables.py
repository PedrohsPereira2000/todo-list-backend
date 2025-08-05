import uuid
from sqlalchemy import Column, String, Text, Numeric, Boolean, DateTime, ForeignKey, JSON, ARRAY
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime, timezone
Base = declarative_base()

class Users(Base):
    __tablename__ = "Users"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, nullable=False)
    nome = Column(String(80), nullable=False)
    sobrenome = Column(String(80), nullable=False)
    email = Column(String(150), nullable=False)
    password = Column(String(40), nullable=False)
    criado_em = Column(DateTime, nullable=False, default=datetime.strptime(datetime.utcnow().replace(tzinfo=timezone.utc).strftime("%Y-%m-%d %H:%M:%S"), "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc))
    atualizado_em = Column(DateTime, nullable=True)
    deletado = Column(Boolean, nullable=False, default=False)