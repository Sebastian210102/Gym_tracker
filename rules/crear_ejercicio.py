from dataclasses import dataclass

@dataclass
class Ejercicio:

    nombre : str
    musculo : str
    ejercicio_id : int
    brujula : bool = False



banca = Ejercicio("press banca", "Pecho")

print(banca)

