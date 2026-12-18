from pydantic import BaseModel, Field
from datetime import date

class Ejercicio(BaseModel):

    ejercicio_id : int  = Field(gt=0)
    nombre : str 
    musculo : str
    brujula : bool = False

class DiaEntrenamiento(BaseModel):
    dia_id : int = Field(gt=0)
    mes_id : int = Field(gt=0)
    semana: int = Field(gt=0)
    fecha : date


class Serie(BaseModel):
    ejercicio_id : int = Field(gt=0)
    dia_id : int= Field(gt=0)
    serie_id : int = Field(gt=0)
    num_serie: int = Field(gt=0)
    peso: float = Field(gt = 0)
    repeticiones : int = Field(gt = 0, le = 30) 
    rir : int | None  = Field(default=None, le = 6, ge =0)

class Mesociclo(BaseModel):
    mes_id : int = Field(gt=0)
    fecha_inicio : date 
    fecha_fin: date 



