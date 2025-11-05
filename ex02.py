fruta = input("Escolha a fruta: ")
print ("Banana")
print ("Maçã")
print ("Uva")
print ("Manga")

match fruta:
    case "maçã":
        print("É uma maçã")
    case "banana":
        print("É uma banana")
    case _:
        print("Escolha errada - é outra fruta")