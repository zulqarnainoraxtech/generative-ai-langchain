from pydantic import BaseModel,EmailStr,Field
from typing import Optional

class Student(BaseModel):
    name: str = 'zulqarnain'
    age: Optional[int] = None
    email: EmailStr
    cgpa : float = Field(ge=0,lt=10)
    
new_student = {'age':45, 'email':'abc@gmail.com','cgpa':'2.5'}
student = Student(**new_student)

print(student)  
