mes = int(input("Escolha um número de 1 a 12, correpondente aos meses do ano: "))

match mes:
    case 1: 
        print("Você escolheu Janeiro!")
    case 2:
        print("Você escolheu Fevereiro!")
    case 3:
        print("Você escolheu Março!")
    case 4:
        print("Você escolheu Abril!")
    case 5:
        print("Você escolheu Maio!")
    case 6:
        print("Você escolheu Junho!")
    case 7:
        print("Você escolheu Julho!")
    case 8:
        print("Você escolheu Setembro!")
    case 9:
        print("Você escolheu Agosto!")
    case 10:
        print("Você escolheu Outubro!")
    case 11:
        print("Você escolheu Novembro!")
    case 12:
        print("Você escolheu Dezembro!")
    case _:
        print("Número inválido.")
