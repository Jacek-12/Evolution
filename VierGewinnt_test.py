import pytest

from VierGewinnt import Spieler, Spielzustaende, VierGewinnt


def leeres_brett():
  return [[None] * 6 for _ in range(7)]


@pytest.fixture
def spiel():
  """Frisches Spiel mit eigenem Brett (umgeht das geteilte Klassenattribut)."""
  s = VierGewinnt()
  s.spielbrett = leeres_brett()
  return s


def spiele(spiel, spalten):
  for spalte in spalten:
    spiel.ziehe(spalte)


# ---------- Anfangszustand ----------

def test_anfangszustand(spiel):
  assert spiel.spielzustand == Spielzustaende.LAUFEND
  assert spiel.spieler == Spieler.SPIELER_A
  assert all(feld is None for spalte in spiel.spielbrett for feld in spalte)


# ---------- Züge ----------

def test_stein_faellt_nach_unten(spiel):
  spiel.ziehe(3)
  assert spiel.spielbrett[3][0] == Spieler.SPIELER_A
  assert spiel.spielbrett[3][1] is None


def test_steine_stapeln_sich(spiel):
  spiele(spiel, [2, 2])
  assert spiel.spielbrett[2][0] == Spieler.SPIELER_A
  assert spiel.spielbrett[2][1] == Spieler.SPIELER_B


def test_spieler_wechselt_nach_jedem_zug(spiel):
  spiel.ziehe(0)
  assert spiel.spieler == Spieler.SPIELER_B
  spiel.ziehe(1)
  assert spiel.spieler == Spieler.SPIELER_A


@pytest.mark.parametrize("spalte", [-1, 7, 100])
def test_ungueltige_spalte_wirft_valueerror(spiel, spalte):
  with pytest.raises(ValueError):
    spiel.ziehe(spalte)
  assert spiel.spieler == Spieler.SPIELER_A


@pytest.mark.parametrize("spalte", [0, 6])
def test_randspalten_sind_gueltig(spiel, spalte):
  spiel.ziehe(spalte)
  assert spiel.spielbrett[spalte][0] == Spieler.SPIELER_A


def test_volle_spalte_wirft_valueerror(spiel):
  spiele(spiel, [0] * 6)  # abwechselnd A/B, kein Sieg
  assert spiel.spielzustand == Spielzustaende.LAUFEND
  spieler_vorher = spiel.spieler
  with pytest.raises(ValueError):
    spiel.ziehe(0)
  assert spiel.spieler == spieler_vorher


# ---------- Gewinnen ----------

def test_horizontaler_sieg(spiel):
  spiele(spiel, [0, 0, 1, 1, 2, 2, 3])
  assert spiel.spielzustand == Spielzustaende.GEWONNEN
  assert spiel.spieler == Spieler.SPIELER_A


def test_horizontaler_sieg_durch_stein_in_der_mitte(spiel):
  spiele(spiel, [0, 0, 1, 1, 3, 3, 2])
  assert spiel.spielzustand == Spielzustaende.GEWONNEN
  assert spiel.spieler == Spieler.SPIELER_A


def test_vertikaler_sieg(spiel):
  spiele(spiel, [0, 1, 0, 1, 0, 1, 0])
  assert spiel.spielzustand == Spielzustaende.GEWONNEN
  assert spiel.spieler == Spieler.SPIELER_A


def test_diagonaler_sieg_aufsteigend(spiel):
  spiele(spiel, [0, 1, 1, 2, 3, 2, 2, 3, 6, 3, 3])
  assert spiel.spielzustand == Spielzustaende.GEWONNEN
  assert spiel.spieler == Spieler.SPIELER_A


def test_diagonaler_sieg_absteigend(spiel):
  spiele(spiel, [6, 5, 5, 4, 3, 4, 4, 3, 0, 3, 3])
  assert spiel.spielzustand == Spielzustaende.GEWONNEN
  assert spiel.spieler == Spieler.SPIELER_A


def test_spieler_b_kann_gewinnen(spiel):
  spiele(spiel, [0, 1, 0, 1, 0, 1, 6, 1])
  assert spiel.spielzustand == Spielzustaende.GEWONNEN
  assert spiel.spieler == Spieler.SPIELER_B


def test_drei_in_einer_reihe_reichen_nicht(spiel):
  spiele(spiel, [0, 0, 1, 1, 2])
  assert spiel.spielzustand == Spielzustaende.LAUFEND


def test_kein_sieg_ueber_den_brettrand_hinweg(spiel):
  # A: Spalten 5, 6, 0, 1 in der untersten Reihe -> darf nicht zählen
  spiele(spiel, [5, 5, 6, 6, 0, 0, 1])
  assert spiel.spielzustand == Spielzustaende.LAUFEND


def test_nach_sieg_ist_kein_zug_mehr_moeglich(spiel):
  spiele(spiel, [0, 1, 0, 1, 0, 1, 0])
  with pytest.raises(RuntimeError):
    spiel.ziehe(2)


# ---------- Unentschieden ----------

def test_unentschieden_bei_vollem_brett(spiel):
  # Muster ohne vier in einer Reihe: Feld (spalte, reihe) gehört A, wenn
  # (reihe + verschiebung) gerade ist; verschiebung = 1 für Spalten 3-5.
  for spalte in range(7):
    verschiebung = 1 if spalte in (3, 4, 5) else 0
    for reihe in range(6):
      spiel.spielbrett[spalte][reihe] = (
        Spieler.SPIELER_A if (reihe + verschiebung) % 2 == 0 else Spieler.SPIELER_B
      )
  # Letztes Feld freilassen: (6, 5) gehört im Muster Spieler B
  spiel.spielbrett[6][5] = None
  spiel.spieler = Spieler.SPIELER_B

  spiel.ziehe(6)

  assert spiel.spielzustand == Spielzustaende.UNENTSCHIEDEN


def test_nach_unentschieden_ist_kein_zug_mehr_moeglich(spiel):
  spiel.spielzustand = Spielzustaende.UNENTSCHIEDEN
  with pytest.raises(RuntimeError):
    spiel.ziehe(0)


# ---------- Bekannter Fehler ----------

def test_spielbrett_wird_nicht_zwischen_instanzen_geteilt(monkeypatch):
  # `spielbrett` ist ein Klassenattribut -> alle Instanzen teilen sich das Brett.
  # Dieser Test schlägt aktuell fehl und deckt genau diesen Fehler auf.
  monkeypatch.setattr(VierGewinnt, "spielbrett", leeres_brett())
  spiel1 = VierGewinnt()
  spiel2 = VierGewinnt()

  spiel1.ziehe(0)

  assert spiel2.spielbrett[0][0] is None