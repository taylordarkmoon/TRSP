import re
from typing import Annotated
from pydantic import BaseModel, Field, StringConstraints, field_validator, ValidationError


class User(BaseModel):
    name: str 
    id: int 

# Задание 1.5*
    
class UUser(BaseModel):
    name: str 
    age: int 
    
class CheckAgeUser(BaseModel):
     name: str 
     age: int 
     is_adult: bool

# Задание 2.1 и 2.2
class Feedback(BaseModel):
    name :str = Field(min_length=2 ,max_length= 50, strip_whitespace=True)
    message :str = Field(min_length=10,max_length= 500, strip_whitespace=True)

    @field_validator('message')
    @classmethod
    def message_validate(cls, v: str):

        if re.search('ĸринж', v.lower()) :
         raise ValueError("Использование недопустимых слов")
        elif re.search("рофл", v.lower()):
          raise ValueError("Использование недопустимых слов")
        elif re.search("вайб", v.lower()):
          raise ValueError("Использование недопустимых слов")
        return v