from pydantic import BaseModel
from typing import Optional

class SignUpModel(BaseModel):
    id: Optional[int]
    username:str
    email:str
    password: str
    is_staff: Optional[bool]
    is_active: Optional[bool]

    class Config:
        org_mode = True
        schema_extra={
            'example':{
                'username':"admin",
                'email':"uzcoding54@gmail.com",
                'password':"root",
                'is_staff':False,
                'is_active':True
            }
        }

        