from personnage import Personnage


class Magicien(Personnage):
    """Lance une boule de feu (12 dégâts, coûte 5 de mana). Sans assez de mana : coup de bâton (2 dégâts)."""

    def __init__(self, nom: str, pv: int, mana: int) -> None:
        # À COMPLÉTER : attributs _mana et _mana_max (le mana de départ est aussi le maximum)
        super().__init__(nom, pv)
        self._mana : int = mana
        self._mana_max : int = mana

    def get_mana(self) -> int:
        return self._mana

    def attaquer(self) -> int:
        Boule_feu = 12
        Coup_baton = 2
        if self._mana >= 5 :
            self._mana -= 5
            return Boule_feu
        else :
            return Coup_baton

    def boire_potion(self) -> None:
        self._mana = min(self._mana_max, self._mana+10)

    def __str__(self) -> str:
        # Exemple : "Merlin (30/30 PV) [40 mana]"
        return f"{self._nom} ({self._pv}/{self._pv_max}) [{self._mana} mana]"
