from VierGewinnt import Spieler, Spielzustaende, VierGewinnt

my_game = VierGewinnt()

while my_game.spielzustand == Spielzustaende.LAUFEND:
  for i in my_game.spielbrett:
    print(i)

  print("")
  print(my_game.spieler)
  print("")

  my_game.ziehe(int(input("Was willst du ziehen (0 bis 6)? \n")))

  print("")

print(f"Spielausgang: {my_game.spielzustand}")
print(f"Spielausgang: {my_game.spieler}")