from sqlalchemy import Column, Integer, String, Date, Numeric, Index
from sqlalchemy.orm import relationship
from .database import Base


class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    account_id = Column(String, unique=True, nullable=False, index=True)
    meter_id = Column(String)
    agreement_start_date = Column(Date)
    agreement_end_date = Column(Date)
    agreement_id = Column(String)
    address = Column(String)

    # Index on account_id for foreign key relationship queries
    __table_args__ = (
        Index('idx_account_id', 'account_id'),
    )


class Meter(Base):
    __tablename__ = "meters"

    id = Column(Integer, primary_key=True, index=True)
    account_id = Column(String, nullable=False, index=True)
    total_daily_usage_kwh = Column(Numeric(10, 2), nullable=False)
    date = Column(Date, nullable=False)

    # Composite index on (account_id, date) for efficient queries
    __table_args__ = (
        Index('idx_account_date', 'account_id', 'date'),
    )
