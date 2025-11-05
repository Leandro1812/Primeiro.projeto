numero = int(input("Escolha um número de 1 a 7, correpondente ao dia da semana: "))
# numero = input("Escolha um número de 1 a 7, correpondente ao dia da semana: ")))
match numero:
    case 1: # case "1":
        print("Você escolheu Domingo!")
    case 2:
        print("Você escolheu Segunda-Feira!")
    case 3:
        print("Você escolheu Terça-Feira!")
    case 4:
        print("Você escolheu Quarta-Feira!")
    case 5:
        print("Você escolheu Quinta-Feira!")
    case 6:
        print("Você escolheu Sexta-Feira!")
    case 7:
        print("Você escolheu Sábado!")
    case _:
        print("Número inválido.")
