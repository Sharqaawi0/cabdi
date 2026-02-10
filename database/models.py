from sqlalchemy import Column, Integer, String, ForeignKey, Float, DateTime
from sqlalchemy.orm import relationship
from database import Base


class Customer(Base):
    __tablename__ = 'customers'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True)
    created_at = Column(DateTime, nullable=False)

    transactions = relationship('Transaction', back_populates='customer')

class Transaction(Base):
    __tablename__ = 'transactions'

    id = Column(Integer, primary_key=True, autoincrement=True)
    amount = Column(Float, nullable=False)
    date = Column(DateTime, nullable=False)
    customer_id = Column(Integer, ForeignKey('customers.id'))

    customer = relationship('Customer', back_populates='transactions')

class Campaign(Base):
    __tablename__ = 'campaigns'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    start_date = Column(DateTime, nullable=False)
    end_date = Column(DateTime, nullable=False)

class FinancialData(Base):
    __tablename__ = 'financial_data'

    id = Column(Integer, primary_key=True, autoincrement=True)
    revenue = Column(Float, nullable=False)
    expenses = Column(Float, nullable=False)
    date = Column(DateTime, nullable=False)
    campaign_id = Column(Integer, ForeignKey('campaigns.id'))

    campaign = relationship('Campaign')