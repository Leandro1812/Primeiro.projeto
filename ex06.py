idade = int(input("Digite sua Idade: "))

match idade:
    case _ if idade < 12:
        print("Você é criança!")
    case _ if idade < 18:
        print("Você é Adolescente!")
    case _ if idade < 60:
        print("Você é Adulto!")
    case _ if idade >= 60:
        print("Você tem a Melhor Idade!")
    case _:
        print("Idade Inválida.")
