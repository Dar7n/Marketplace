from sqlalchemy import Column, Float, Integer, String

from .database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(80), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    category = Column(String(120), nullable=False, index=True)
    price = Column(Integer, nullable=False)
    rating = Column(Float, nullable=False, default=0)
    orders = Column(Integer, nullable=False, default=0)
    badge = Column(String(80), nullable=False, default="")
    image = Column(String(1000), nullable=False, default="")
