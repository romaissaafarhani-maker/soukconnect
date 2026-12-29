"""US-32 : alerte de stock bas (pattern Observer)."""

from dataclasses import dataclass

from soukconnect.commande import Commande
from soukconnect.produit import ProduitEnStock


@dataclass(frozen=True)
class Alerte:
    cooperative: str
    sku: str
    stock_restant: int


class AlerteStock:
    """Abonné à « commande_payee » : garde la liste des produits presque épuisés."""

    def __init__(self, seuil: int = 5) -> None:
        self.seuil = seuil
        self.alertes: list[Alerte] = []

    def sur_commande_payee(self, commande: Commande) -> None:
        for ligne in commande.lignes:
            produit = ligne.produit
            # Seuls les produits stockés d'une coopérative peuvent déclencher une alerte
            if not isinstance(produit, ProduitEnStock) or produit.cooperative is None:
                continue
            # Le stock a déjà été réservé à la création de la commande
            if produit.stock < self.seuil:
                alerte = Alerte(produit.cooperative.nom, produit.sku, produit.stock)
                self.alertes.append(alerte)
