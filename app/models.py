from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.database import BASE
from datetime import datetime,date

class BookAuther(BASE):
    __tablename__ = "book_auters"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    hashed_password = Column(String, nullable=False)

    books = relationship("Book", back_populates="auther",cascade="all,delete-orphan")



class Book(BASE):
    __tablename__ = "books"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    auther_id = Column(Integer, ForeignKey("book_auters.id"))
    published_on = Column(date, default=date.today)

    auther = relationship("BookAuther", back_populates="books")



  
    

