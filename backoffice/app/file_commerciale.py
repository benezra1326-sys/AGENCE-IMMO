"""File de suivi en lecture seule, sans envoi ni modification de statut."""
from datetime import datetime, timezone

STATUTS_FERMES = {"vendu", "perdu", "archive", "refus", "desinscrit", "oppose"}

def priorites(cx, *, maintenant=None, limite=50):
    """Exclut les tests et dossiers fermés. Une demande d'appel non traitée
    prime sur les dossiers nouveaux. Aucun score démographique.
    Les statuts inconnus restent visibles pour revue manuelle.
    """
    if not isinstance(limite, int) or not 1 <= limite <= 500:
        raise ValueError("limite hors plage")
    now = maintenant or datetime.now(timezone.utc)
    if now.tzinfo is None:
        raise ValueError("date sans fuseau")
    rows = cx.execute("""SELECT p.id, p.type, p.statut, p.source, p.zone,
        p.budget, p.delai, p.appel_demande, p.cree_le, p.maj_le,
        (SELECT MAX(i.cree_le) FROM interactions i
         WHERE i.prospect_id=p.id AND i.sens='entrant') AS dernier_entrant,
        (SELECT MAX(i.cree_le) FROM interactions i
         WHERE i.prospect_id=p.id AND i.sens='sortant') AS dernier_sortant
        FROM prospects p WHERE p.fictif=0""").fetchall()
    result = []
    for row in rows:
        p = dict(row)
        statut = p["statut"].strip().lower()
        if statut in STATUTS_FERMES:
            continue
        entrant = p["dernier_entrant"]
        sortant = p["dernier_sortant"]
        attente = bool(entrant and (not sortant or entrant > sortant))
        if statut == "appel_demande" and attente:
            rang, action = 0, "Verifier et traiter la demande d'appel"
        elif attente:
            rang, action = 1, "Lire la demande et preparer une reponse"
        elif statut == "nouveau":
            rang, action = 2, "Verifier la qualification"
        else:
            rang, action = 3, "Revoir le dossier et la prochaine action"
        age = None
        if attente:
            try:
                dt = datetime.fromisoformat(entrant)
                if dt.tzinfo is not None:
                    age = max(0, int((now-dt).total_seconds() // 60))
            except (ValueError, TypeError):
                pass
        p.update(priorite=rang, action=action, attente_minutes=age)
        result.append(p)
    result.sort(key=lambda p: (p["priorite"], p["dernier_entrant"] or p["cree_le"], p["id"]))
    return result[:limite]
