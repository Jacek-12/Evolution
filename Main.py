from VierGewinnt import Spielzustaende, VierGewinnt

my_game = VierGewinnt()

while my_game.spielzustand == Spielzustaende.LAUFEND: # Unentschieden funktioniert nicht.
  i = 0
  for x in my_game.spielbrett:
    out = str(i) + " "
    for y in x:
      if y == None:
        out = out + "         "
      else:
        out = out + y.value
      out = out + " < "
    print(out)
    i += 1

  print("")

  my_game.ziehe(int(input(f"Was will {my_game.spieler.value} ziehen (0 bis 6)? ")))

  print("")

print(f"Spielausgang: {my_game.spielzustand.value}")
print(f"Zuletzt gezogen: {my_game.spieler.value}")