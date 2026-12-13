from dataclasses import dataclass
@dataclass
class Rotte:
    id_magazzino1: int
    id_magazzino2: int
    distanza: float
    tipo_strada: str

    def get_peso(self):
        self.distanza = float(self.distanza) #converto in float perché il campo è definito come decimal nel database
        if self.tipo_strada == "autostrada":
            return self.distanza * 1
        elif self.tipo_strada == "statale":
            return self.distanza * 1.5
        elif self.tipo_strada == "sterrata":
            return self.distanza * 2
        return self.distanza