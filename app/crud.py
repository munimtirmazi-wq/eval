# crud operations on book and book auther 

from fastapi import Request
from sqlalchemy.orm import Session
from httpcore import request
from app import models,schemas
from sqlalchemy.orm import session 
from fastapi import Depends
from app.database import get_db
from app.auth import get_password_hash

class CreateAuthor:
def get_auther_by_id(auther_id: int, db: Session=Depends(get_db)):
    return db.query(models.BookAuther).filter(models.BookAuther.id==auther_id).first()

def get_auther_by_email(auther_email: str, db: Session= Depends(get_db)):
    return db.query(models.BookAuther).filter(models.BookAuther.email==auther_email).first()

def get_auther_by_name(auther_name: str, db: Session=Depends(get_db)):
    return db.query(models.BookAuther).filter(models.BookAuther.name==auther_name).first()

def create_auther(auther: Request,db: Session=Depends(get_db)):
    new_auther = models.BookAuther(
        name=auther.name,
        email=auther.email,
        pwd=get_password_hash(auther.pwd)

    )
    db.add(new_auther)
    db.commit()
    db.refresh()
    return new_auther

def get_book_by_id(book_id: int, db: Session= Depends(get_db)):
    return db.query(models.Book).filter(models.Book.id==book_id).first()

def get_book_by_title(book_title: str, db: Session= Depends(get_db)):
    return db.query(models.Book).filter(models.Book.title==book_title).first()

def get_book_by_auther_id(auther_id: int, db:Session=Depends(get_db)):
    return db.query(models.Book).filter(models.Book.auther_id==auther_id).all()

def get_all_books(db:Session=Depends(get_db)):
    return db.query(models.Book).all()

def create_book(book: Request, db: Session=Depends(get_db)):
    new_book= models.Book(
        id=book
    )

