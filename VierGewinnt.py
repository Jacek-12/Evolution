from enum import Enum

class Spieler(Enum):
  SPIELER_A = "Spieler_A"
  SPIELER_B = "Spieler_B"

class Spielzustaende(Enum):
  UNENTSCHIEDEN = "Unentschieden"
  LAUFEND = "Laufend"
  GEWONNEN = "Gewonnen"

class VierGewinnt:
  def __init__(self):
    self.spielbrett = [
      [None, None, None, None, None, None], 
      [None, None, None, None, None, None], 
      [None, None, None, None, None, None], 
      [None, None, None, None, None, None], 
      [None, None, None, None, None, None], 
      [None, None, None, None, None, None], 
      [None, None, None, None, None, None]
    ]

    self.spielzustand = Spielzustaende.LAUFEND
    self.spieler = Spieler.SPIELER_A

  def ziehe(self, spalte: int):
    if self.spielzustand != Spielzustaende.LAUFEND:
      raise RuntimeError("Das Spiel läuft nicht mehr.")

    if spalte < 0 or spalte > 6:
      raise ValueError("Der Parameter spalte muss zwischen 0 und 6 sein.")

    if None not in self.spielbrett[spalte]:
      raise ValueError(f"Die Spalte {spalte} ist voll.")

    position = (spalte, self.spielbrett[spalte].index(None))

    self.spielbrett[position[0]][position[1]] = self.spieler

    self._aktualisiere_spielzustand(position)

    if self.spielzustand == Spielzustaende.LAUFEND:
      if self.spieler == Spieler.SPIELER_A:
        self.spieler = Spieler.SPIELER_B
      else:
        self.spieler = Spieler.SPIELER_A

  def _aktualisiere_spielzustand(self, position: tuple):
    hintereinander = [1, 1, 1, 1]

    # Horizontal testen
    for i in range(3):
      if position[0]+i+1 > 6:
        break
      if self.spielbrett[position[0]+i+1][position[1]] == self.spieler:
        hintereinander[0] += 1
      else:
        break

    for i in range(3):
      if position[0]-i-1 < 0:
        break
      if self.spielbrett[position[0]-i-1][position[1]] == self.spieler:
        hintereinander[0] += 1
      else:
        break

    # Vertikal testen
    for i in range(3):
      if position[1]+i+1 > 5:
        break
      if self.spielbrett[position[0]][position[1]+i+1] == self.spieler:
        hintereinander[1] += 1
      else:
        break

    for i in range(3):
      if position[1]-i-1 < 0:
        break
      if self.spielbrett[position[0]][position[1]-i-1] == self.spieler:
        hintereinander[1] += 1
      else:
        break

    # Diagonal testen (-3, -3) -> (+3, +3)
    for i in range(3):
      if position[0]+i+1 > 6:
        break
      if position[1]+i+1 > 5:
        break
      if self.spielbrett[position[0]+i+1][position[1]+i+1] == self.spieler:
        hintereinander[2] += 1
      else:
        break

    for i in range(3):
      if position[0]-i-1 < 0:
        break
      if position[1]-i-1 < 0:
        break
      if self.spielbrett[position[0]-i-1][position[1]-i-1] == self.spieler:
        hintereinander[2] += 1
      else:
        break

    # Diagonal testen (+3, -3) -> (-3, +3)
    for i in range(3):
      if position[0]-i-1 < 0:
        break
      if position[1]+i+1 > 5:
        break
      if self.spielbrett[position[0]-i-1][position[1]+i+1] == self.spieler:
        hintereinander[3] += 1
      else:
        break

    for i in range(3):
      if position[0]+i+1 > 6:
        break
      if position[1]-i-1 < 0:
        break
      if self.spielbrett[position[0]+i+1][position[1]-i-1] == self.spieler:
        hintereinander[3] += 1
      else:
        break

    for i in hintereinander:
      if i >= 4:
        self.spielzustand = Spielzustaende.GEWONNEN
        return

    if not any(x is None for sublist in self.spielbrett for x in sublist):
      self.spielzustand = Spielzustaende.UNENTSCHIEDEN