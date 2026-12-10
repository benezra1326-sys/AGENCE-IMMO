import unittest
from datetime import datetime, timezone
from app.db import connexion
from app.file_commerciale import priorites

class TestFileCommerciale(unittest.TestCase):
    def setUp(self):
        self.cx = connexion(":memory:")
        self.addCleanup(self.cx.close)
        self.now = datetime(2026, 12, 10, 9, tzinfo=timezone.utc)

    def ajouter(self, pid, statut, fictif=0, sortant=False):
        t = "2026-12-10T08:00:00+00:00"
        self.cx.execute("INSERT INTO prospects(id,statut,fictif,cree_le,maj_le) VALUES(?,?,?,?,?)",
                        (pid,statut,fictif,t,t))
        self.cx.execute("INSERT INTO interactions(prospect_id,canal,sens,cree_le) VALUES(?,?,?,?)",
                        (pid,"test","entrant",t))
        if sortant:
            self.cx.execute("INSERT INTO interactions(prospect_id,canal,sens,cree_le) VALUES(?,?,?,?)",
                            (pid,"test","sortant","2026-12-10T08:30:00+00:00"))

    def test_priorite_et_exclusions(self):
        self.ajouter("normal","nouveau")
        self.ajouter("appel","appel_demande")
        self.ajouter("faux","appel_demande",1)
        self.ajouter("ferme","vendu")
        self.ajouter("repondu","qualifie",sortant=True)
        rows = priorites(self.cx, maintenant=self.now)
        self.assertEqual([r["id"] for r in rows],["appel","normal","repondu"])
        self.assertEqual(rows[0]["attente_minutes"],60)
        self.assertIsNone(rows[-1]["attente_minutes"])
        self.assertEqual(len(priorites(self.cx, limite=1)),1)
        self.assertEqual(self.cx.execute("SELECT COUNT(*) FROM prospects").fetchone()[0],5)

    def test_limite(self):
        with self.assertRaises(ValueError):
            priorites(self.cx, limite=0)
