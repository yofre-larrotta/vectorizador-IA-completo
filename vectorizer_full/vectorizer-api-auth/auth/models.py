# SQLAlchemy models for User
from sqlalchemy import Table, Column, Integer, String, Boolean, MetaData
metadata = MetaData()

users = Table(
    'users', metadata,
    Column('id', Integer, primary_key=True),
    Column('email', String, unique=True, index=True, nullable=False),
    Column('hashed_password', String, nullable=False),
    Column('is_active', Boolean, default=True),
    Column('role', String, default='user'),
    Column('credits', Integer, default=10),
)
