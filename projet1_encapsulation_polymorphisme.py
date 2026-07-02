"""
Projet 1 - Test SARAA : Encapsulation et Polymorphisme
Thème : un petit garage qui gère différents véhicules.
"""


class Vehicule:
    """Classe de base représentant un véhicule générique."""

    def __init__(self, marque, modele, vitesse_max):
        self._marque = marque
        self._modele = modele
        self.__vitesse_max = vitesse_max  # attribut "privé" -> encapsulation
        self.__vitesse_actuelle = 0

    # --- Encapsulation : accès contrôlé via property ---
    @property
    def vitesse_actuelle(self):
        return self.__vitesse_actuelle

    @vitesse_actuelle.setter
    def vitesse_actuelle(self, valeur):
        if valeur < 0:
            raise ValueError("La vitesse ne peut pas être négative.")
        if valeur > self.__vitesse_max:
            valeur = self.__vitesse_max
        self.__vitesse_actuelle = valeur

    def accelerer(self, increment):
        self.vitesse_actuelle = self.__vitesse_actuelle + increment

    def freiner(self, decrement):
        self.vitesse_actuelle = self.__vitesse_actuelle - decrement

    # --- Méthode destinée à être redéfinie (polymorphisme) ---
    def emettre_son(self):
        return "..."

    def decrire(self):
        return (
            f"{self._marque} {self._modele} "
            f"({self.__vitesse_actuelle}/{self.__vitesse_max} km/h)"
        )


class Voiture(Vehicule):
    """Une voiture : redéfinit emettre_son (polymorphisme)."""

    def emettre_son(self):
        return "Vroum vroum !"


class VeloElectrique(Vehicule):
    """Un vélo électrique : redéfinit aussi emettre_son."""

    def emettre_son(self):
        return "Bzzzzz (moteur silencieux)"


class Moto(Vehicule):
    """Une moto : redéfinit emettre_son différemment."""

    def emettre_son(self):
        return "Vroooooooom !!!"


def demonstration():
    garage = [
        Voiture("Renault", "Clio", 180),
        VeloElectrique("Decathlon", "Elops", 25),
        Moto("Yamaha", "MT-07", 220),
    ]

    for vehicule in garage:
        vehicule.accelerer(30)
        # Polymorphisme : même appel, comportement différent selon la classe
        print(vehicule.decrire(), "->", vehicule.emettre_son())

    # Test de l'encapsulation : on ne peut pas dépasser la vitesse max
    voiture = garage[0]
    voiture.accelerer(1000)
    print("Après tentative d'accélération extrême :", voiture.decrire())

    # Test : on ne peut pas accéder directement à l'attribut privé
    try:
        print(voiture.__vitesse_max)
    except AttributeError as erreur:
        print("Accès direct refusé (encapsulation) :", erreur)


if __name__ == "__main__":
    demonstration()
