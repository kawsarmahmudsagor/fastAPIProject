from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, Float


Base = declarative_base()

class Product(Base):

    #Declaring Table Name: Optional
    __tablename__= "Product"

    #Setting Columns and types and Primary Key
    id = Column(Integer, primary_key = True, index = True)
    name = Column(String)
    description = Column(String)
    price = Column(Float)
    quantity = Column(Integer)