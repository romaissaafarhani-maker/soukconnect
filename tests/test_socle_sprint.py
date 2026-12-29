"""Tests du socle du sprint : bus d'événements et fonctions de texte."""

from soukconnect.evenements import Evenements
from soukconnect.outils import mots_normalises, sans_accents


def test_seuls_les_abonnes_de_l_evenement_sont_prevenus():
    bus, recus = Evenements(), []
    bus.abonner("commande_payee", recus.append)

    bus.publier("commande_payee", "SC-1001")
    bus.publier("autre_evenement", "SC-1002")

    assert recus == ["SC-1001"]


def test_sans_accents():
    assert sans_accents("Théière en cuivre") == "Theiere en cuivre"


def test_mots_normalises():
    assert mots_normalises("L'Huile d'Argan") == ["l", "huile", "d", "argan"]
