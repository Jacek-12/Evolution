from VierGewinnt import Spielzustaende, VierGewinnt
from EvolutionService import EvolutionService
import random

def erstelle_dna():
  anzahl_hidden_layers = random.randint(1, 3)
  anzahl_knoten_hidden_layers = []

  for i in anzahl_hidden_layers:
    anzahl_knoten_hidden_layers.append(random.randint(10, 100))

  anzahl_benoetigter_gewichte = 0

  anzahl_benoetigter_gewichte += 6 * 7 * anzahl_knoten_hidden_layers[0]

  for num in range(anzahl_hidden_layers - 1):
    anzahl_benoetigter_gewichte += anzahl_knoten_hidden_layers[num] * anzahl_knoten_hidden_layers[num + 1]

  anzahl_benoetigter_gewichte += 7 * anzahl_knoten_hidden_layers[-1]