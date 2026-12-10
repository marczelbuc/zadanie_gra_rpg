def rozbij(tekst):
  tokeny = []
  liczba = ""
  for z in tekst:
    if z in "0123456789.":
      liczba = liczba + z
    else:
      if liczba == "-":
        print("Blad dzialanie")
        return None
      if liczba != "":
        tokeny.append(liczba)
        liczba = ""
      if z == " ":
        pass
      elif z == "-" and (len(tokeny) == 0 or tokeny[-1] in ["+", "-", "*", "/", "("]):
        liczba = "-"
      elif z in "+-*/()":
        tokeny.append(z)
      else:
        print("Niedozwolony znak:", z)
        return None
  if liczba == "-":
    print("Blad dzialanie")
    return None
  if liczba != "":
    tokeny.append(liczba)


  for t in tokeny:
    if t not in ["+", "-", "*", "/", "(", ")"]:
      cyfry = 0
      for z in t:
        if z in "0123456789":
          cyfry = cyfry + 1
      if t.count(".") > 1 or cyfry == 0:
        print("Bledna liczba:", t)
        return None
  return tokeny


def priorytet(op):
  if op == "+" or op == "-":
    return 1
  return 2


def onp(tokeny):
  stos = []
  wynik = []
  for x in tokeny:
    if x in ["+", "-", "*", "/"]:
      while len(stos) > 0 and stos[-1] != "(" and priorytet(stos[-1]) >= priorytet(x):
        wynik.append(stos.pop())
      stos.append(x)
    elif x == "(":
      stos.append(x)
    elif x == ")":
      while len(stos) > 0 and stos[-1] != "(":
        wynik.append(stos.pop())
      if len(stos) == 0:
        print("Blad nawiasow")
        return None
      stos.pop()
    else:
      wynik.append(x)
  while len(stos) > 0:
    if stos[-1] == "(":
      print("Blad nawiasow")
      return None
    wynik.append(stos.pop())
  return wynik


def licz(lista):
  stos = []
  for x in lista:
    if x in ["+", "-", "*", "/"]:
      if len(stos) < 2:
        print("Bledne dzialanie")
        return None
      b = stos.pop()
      a = stos.pop()
      if x == "+":
        stos.append(a + b)
      elif x == "-":
        stos.append(a - b)
      elif x == "*":
        stos.append(a * b)
      else:
        if b == 0:
          print("Blad: dzielenie przez zero")
          return None
        stos.append(a / b)
    else:
      stos.append(float(x))
  if len(stos) != 1:
    print("Bledne dzielenie")
    return None
  return stos[0]


tekst = input("Podaj dzielenie: ")
tokeny = rozbij(tekst)
if tokeny != None:
  lista_onp = onp(tokeny)
  if lista_onp != None:
    wynik = licz(lista_onp)
    if wynik != None:
      print("Postac ONP:", " ".join(lista_onp))
      if wynik == int(wynik):
        print("Wynik:", int(wynik))
      else:
        print("Wynik:", wynik)


# Przykład działania:
# Wejście: (3 + 4) * 2
# Postać ONP: 3 4 + 2 *
# Wynik: 14

# Przykłady do sprawdzenia:
# a) (-12 + 5) * 3
# b) 2.5 * (4 + 3)
# c) 2 + 3 * 4
# d) ((2 + 3) * (4 - 1)) / 5
# e) 5 / 0 (oczekiwany komunikat o błędzie)
