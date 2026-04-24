"""Facebook Marketplace location slugs for Panama.

Slugs come from the URL form: facebook.com/marketplace/<slug>/search.
FB also accepts numeric location IDs; slugs are easier to read.
"""

PANAMA_LOCATIONS: dict[str, str] = {
    "panamacity": "Panama City",
    "david": "David (Chiriquí)",
    "colon": "Colón",
    "santiago": "Santiago de Veraguas",
    "chitre": "Chitré",
    "lachorrera": "La Chorrera",
    "arraijan": "Arraiján",
    "penonome": "Penonomé",
    "lasTablas": "Las Tablas",
    "aguadulce": "Aguadulce",
    "bocasdeltoro": "Bocas del Toro",
    "pedregal": "Pedregal",
}

DEFAULT_LOCATION = "panamacity"


def resolve(slug: str) -> str:
    slug = slug.strip().lower()
    if slug in PANAMA_LOCATIONS:
        return slug
    # allow free-form slugs too (FB has thousands); just warn via return
    return slug
