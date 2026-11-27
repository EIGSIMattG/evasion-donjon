import random

from personnage import Personnage


class Archer(Personnage):
    """Tire des flèches (10 dégâts si le tir réussit). Sans flèche : coup de dague (2 dégâts)."""

    def __init__(self, nom: str, pv: int, dexterite: float, fleches: int) -> None:
        super().__init__(nom, pv)
        self._dexterite : float = dexterite
        self._fleches : int = fleches


    def get_fleches(self) -> int:
        return self._fleches

    def attaquer(self) -> int:
        Tire = 10
        Dague= 2
        if self._fleches ==0 :
            return Dague
        elif self._dexterite <= random.random():
            return Tire
        else :
            return 0

    def __str__(self) -> str:
        # Exemple : "Robin (40/40 PV) [15 flèches]"  ->  super().__str__() donne déjà le début !
        return f"{self._nom} ({self._pv}/{self._pv_max}) [{self._fleches} flèches]"
        
