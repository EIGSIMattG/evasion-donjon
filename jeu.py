"""Les règles du jeu, communes au joueur humain (jalon 1) et à l'agent (jalon 2)."""
import time

from personnage import Personnage
from guerrier import Guerrier
from monstre import BESTIAIRE, creer_monstre
from labyrinthe import Labyrinthe, MUR, POTION


def combat(heros: Personnage, monstre: Personnage, pause: float = 0.0) -> bool:
    """Combat automatique au tour par tour : le héros frappe, puis le monstre riposte
    s'il est encore vivant, jusqu'à ce que l'un des deux meure. On affiche chaque coup.
    Retourne True si le héros a gagné.
    `pause` : nombre de secondes d'attente entre deux tours (time.sleep), utile pour l'agent.
    Pour un Guerrier, affichez le calcul de l'armure, par exemple :
        Gobelin riposte : 3 dégâts - 2 bloqués par l'armure = 1 PV perdus -> Conan (39/40 PV)
    (isinstance(heros, Guerrier) dit si le héros est un Guerrier ; get_armure() donne son armure)."""
    print(f"*** {heros.get_nom()} affronte : {monstre} ! ***")
    while True :
        degats = heros.attaquer()
        monstre.subir_degats(degats)
        print(f"{heros._nom} à infliger {degats} dégats -> {monstre._nom} ({monstre.get_pv()}/{monstre.get_pv_max()}PV)")
        if isinstance(heros, Magicien):
            print(f"Il lui reste {heros.get_mana()} points de Mana")
        if isinstance(heros, Archer):
            print(f"Il lui reste {heros.get_fleches()} flèches")
        if monstre.get_pv() <= 0 :
            print(f"{monstre._nom} n'as plus de PV, {heros._nom} a gagné")
            return True
        time.sleep(pause)
        degats = monstre.attaquer()
        heros.subir_degats(degats)
        if isinstance(heros, Magicien):
            print(f"{monstre._nom} à infliger {degats} dégats - {heros.get_armure()} bloqué par l'armure = {degats-heros.get_armure()} -> {heros._nom} ({heros.get_pv()}/{heros.get_pv_max()}PV)")
        else :
            print(f"{monstre._nom} à infliger {degats} dégats -> {heros._nom} ({heros.get_pv()}/{heros.get_pv_max()}PV)")
        if heros.get_pv() <= 0 :
            print(f"{heros._nom} n'as plus de PV, le combat est perdu")
            return False
        time.sleep(pause)



def entrer_case(heros: Personnage, labyrinthe: Labyrinthe, position: tuple[int, int],
                pause: float = 0.0) -> bool:
    """Le héros veut entrer dans la case `position`. Applique les règles et retourne True
    s'il est entré dans la case :
    - mur : afficher « Aïe, un mur ! », il n'entre pas ;
    - monstre (symbole dans BESTIAIRE) : combat ; s'il gagne, la case est vidée et il entre ;
    - potion : il la boit, la case est vidée, il entre ;
    - sinon (couloir, sortie) : il entre."""
    l, c = position
    case = labyrinthe.get_case(l, c)
    match case :
        case "#" :
            print(f"Aïe, un mur !")
            return False
        case "G" :
            if combat(heros, creer_monstre("G")) :
                print(f"{heros._nom} tombe sur un Gobelin")
                labyrinthe.vider_case(l,c)
                return True
            else :
                return False
        case "K" :
            print(f"{heros._nom} tombe sur un Squelette")
            if combat(heros, creer_monstre("K")) :
                labyrinthe.vider_case(l,c)
                return True
            else :
                return False
        case "D" :
            print(f"{heros._nom} tombe sur un Dragon")
            if combat(heros, creer_monstre("D")) :
                labyrinthe.vider_case(l,c)
                return True
            else :
                return False
        case "P":
            heros.boire_potion()
            labyrinthe.vider_case(l,c)
            return True
        case "." :
            return True
        case "H" :
            return True
        case "S" : 
            return True
        case _ :
            return None
