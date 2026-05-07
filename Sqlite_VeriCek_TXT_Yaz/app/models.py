
from pydantic import BaseModel,Field
from typing import Optional

class NotCreate(BaseModel):

    baslik:str=Field(...,min_length=1,max_length=200,description="Not basligi")
    icerik:str=Field(...,min_length=1,description="Not icerigi")
    kategorik:Optional[str]=Field("Genel",max_length=50,description="Not kategorisi")

    class Config:
        json_shema_extra={
            "example":{

                "baslik": "FastAPI Notları",
                "icerik": "Bugün modüler yapı öğrendim",
                "kategori": "Eğitim"
            } 
            
        }

    class Not(BaseModel):
        id:int
        baslik:str
        icerik:str
        kategorik:str
        tarih:str

    
    class ApiResponse(BaseModel):

        mesaj:str
        data:Optional[dict]=None

