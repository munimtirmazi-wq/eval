from pydantic import ConfigDict
from pydantic import BaseModel,EmailStr,Field
from datetime import date
from typing import Optional



class BookAuther(BaseModel):
    name: str = Field(...,min_length=3)
    email: EmailStr = Field(...)


class BookAurtherCreate(BookAuther):
    pwd: str = Field(...) 

class BookAutherOut(BookAuther):
    id:int
    name: str
    email:EmailStr

    model_config =ConfigDict(from_attributes=True) 

class Book(BaseModel):
    title: str = Field(...,min_length=3)
    content: str = Field(...,min_length=3)
    published_on: date = Field(...,default=date.today)


class BookCreate(Book):
    pass

class BookUpdate(BaseModel):
    title: Optional[str]=None
    content: Optional[str]=None
    published_on: Optional[date]=None
    
    

class BookOut(Book):
    id:int
    title: str
    content: str
    published_on: date
    model_config =ConfigDict(from_attributes=True)  
  