"""US-33 : recherche par mots-clés avec un index inversé."""

from soukconnect.outils import mots_normalises
from soukconnect.produit import Produit

MOTS_VIDES = {"a", "au", "d", "de", "des", "du", "en", "et", "l", "la", "le", "les", "un", "une"}


class IndexTexte:
    """Pour chaque mot, l'ensemble des SKU dont le nom contient ce mot."""

    def __init__(self) -> None:
        self._index: dict[str, set[str]] = {}
        self._produits: dict[str, Produit] = {}

    def indexer(self, produit: Produit) -> None:
        self._produits[produit.sku] = produit
        for mot in self._mots_utiles(produit.nom):
            self._index.setdefault(mot, set()).add(produit.sku)

    def rechercher(self, requete: str) -> list[Produit]:
        """Produits contenant tous les mots de la requête, triés par nom."""
        mots = self._mots_utiles(requete)
        if not mots:
            return []
        skus = set.intersection(*(self._index.get(mot, set()) for mot in mots))
        return sorted((self._produits[sku] for sku in skus), key=lambda p: p.nom)

    @staticmethod
    def _mots_utiles(texte: str) -> list[str]:
        return [mot for mot in mots_normalises(texte) if mot not in MOTS_VIDES]
