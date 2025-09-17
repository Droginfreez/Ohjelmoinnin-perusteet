#Ohjelmointiprojekti - Joonatan Karhu



#Osion 1 funktio
def Osio1():
  print("-- Osio 1 --")
  numero1 = int(input("Anna luku 1: "))
  numero2 = int(input("Anna luku 2: "))
  tulos = numero1 + numero2
  print("Tulos on " +str(tulos))
  print("")
  Osio3()

#Osion 2 funktio
def Osio2():
  print("-- Osio 2 --")
  kuukaudet = int(input("Anna tukikuukaudet: "))
  
  if (kuukaudet > 12):
    print("Syötä opintotukikuukaudet vuodessa väliltä 1-12")
    Osio2()
  tuenMaara = float(input("Anna opintotuen määrä: "))
  kokonaisTuki = kuukaudet * tuenMaara
  print("Opintotuen määrä on " +str(kokonaisTuki) + "€ vuodessa")
  print("")
  Osio3()

#Osion 3 funktio
def Osio3():
  print("0 - Lopeta ohjelma")
  print("1 - Plus-laskin ")
  print("2 - Opintotuki")
  print("3 - Ohjeet")
  valitseOsio = input("Valitse toiminto 0-3: ")
  
  if (valitseOsio == "1"):
    Osio1()
    
  elif (valitseOsio == "2"):
    Osio2()
    
  elif (valitseOsio == "3"):
    Osio3()
    
  elif (valitseOsio == "4"):
    Osio4()
  
  elif (valitseOsio == "5"):
    Osio5()
    
  elif (valitseOsio == "0"):
    print("Suljetaan ohjelma")
    return()

  else:
    print("Syötä vaadittu arvo")
    print()
    Osio3()

#Osion 4 funktio
def Osio4():
  print("-- Osio 4 --")
  Osio3()

#Osion 5 funktio
def Osio5():
  print("-- Osio 5 --")
  Osio3()
  
Osio3()

#Kirjoita loppuosioiden funktiot samalla kaavalla...

#Ylle kirjoitettujen funktioiden kutsut ja kommentti siitä mitä opit kyseisessä osiossa:

#Tässä viikkotehtävässä ei tullut mitään uutta, sillä olin aikaisemmassa koulutuksessa ohjelmoinut javalla 
#ja sitä pystyi helposti soveltamaan tähän
#Osio1()

#Viikkotehtävä 2 piti vähän virkistellä muistia tyypeistä ja muuttujista, mutta aika hyvin oli mielessä
#miten niitä hyödynnetään. Aluksi yritin tehdä "tuenMaara" kohtaa ilman liukuluku- tyyppiä ja tulokseksi tuli sekalaisia numeroita.
#Osio2()

#Kommentoi osiossa käsiteltyjä asioita ja kerro mitä opit osiossa ja/tai mikä jäi epäselväksi.
#Osio3()

#Kommentoi osiossa käsiteltyjä asioita ja kerro mitä opit osiossa ja/tai mikä jäi epäselväksi.
#Osio4()

#Kommentoi osiossa käsiteltyjä asioita ja kerro mitä opit osiossa ja/tai mikä jäi epäselväksi.
#Osio5()