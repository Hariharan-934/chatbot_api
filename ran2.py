from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()
class books:
    id:int
    tittle:str
    year:int
    lang:str
    des:str
    def __init__(self,id,tittle,year,lang,des):
        self.id=id
        self.tittle=tittle
        self.year=year
        self.lang=lang
        self.des=des
allbookks=[
            books(1,"name1",1234,"lang1","des1"),
            books(2,"name1",1,"lang1","des1"),
            books(3,"name1",1234,"lang2","des2"),
            books(4,"name4",123,"lang1","des2"),
            books(5,"name5",12,"lang3","des3")
        ]
# class books(BaseModel):
#     id:int = fiel
#     tittle:str
#     year:int
#     lang:str
#     des:str
    
    
@app.get('/b')
def get_all():
    return allbookks

@app.get('/n')
def get_name(id:int):
    for i in allbookks:
        if i.id==id:
            return i
        
@app.get('/d')
def get_name(des):
    a=[]
    for i in allbookks:
        if i.des.casefold()==des.casefold():
            a.append(i)
    return a       
    
        