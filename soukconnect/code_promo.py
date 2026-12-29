"""Codes promo : remise en pourcentage, avec expiration et montant minimum."""

import re
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from soukconnect.exceptions import CodePromoInvalide
from soukconnect.outils import arrondir

FORMAT_CODE = re.compile(r"[A-Z0-9]{4,20}")


@dataclass(frozen=True)
class CodePromo:
    code: str
    pourcentage: int
    expire_le: date | None = None
    montant_minimum: Decimal = Decimal("0")

    def __post_init__(self):
        # object.__setattr__ est nécessaire car la dataclass est figée
        object.__setattr__(self, "code", self.code.strip().upper())
        if not FORMAT_CODE.fullmatch(self.code):
            raise ValueError("Le code doit contenir 4 à 20 lettres ou chiffres")
        if not 1 <= self.pourcentage <= 50:
            raise ValueError("Le pourcentage doit être compris entre 1 et 50")

    def remise(self, sous_total: Decimal, aujourd_hui: date) -> Decimal:
        """Renvoie le montant de la remise, arrondi au centime."""
        if self.expire_le is not None and aujourd_hui > self.expire_le:
            raise CodePromoInvalide(f"Le code {self.code} a expiré")
        if sous_total < self.montant_minimum:
            raise CodePromoInvalide(f"Montant minimum non atteint : {self.montant_minimum} DH")
        return arrondir(sous_total * self.pourcentage / Decimal("100"))


@dataclass(frozen=True)
class RemiseCodePromo:
    """Adaptateur : permet à une commande d'utiliser un code promo comme remise."""

    code_promo: CodePromo
    aujourd_hui: date

    def appliquer(self, montant: Decimal) -> Decimal:
        return montant - self.code_promo.remise(montant, self.aujourd_hui)
