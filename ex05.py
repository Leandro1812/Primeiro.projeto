n1 = float(input("Digite o 1° número: "))
n2 = float(input("Digite o 2° número: "))
simbolo = input("Escolha um Símbolo de Operação (+,-,*,/): ")

match simbolo:
    case "+":
        total = n1 + n2
        print(f"A Soma de {n1} e {n2} é {total}")
    case "-":
        total = n1 - n2
        print(f"A Subtração de {n1} e {n2} é {total}")
    case "*":
        total = n1 * n2
        print(f"A Multiplicação de {n1} e {n2} é {total}")
    case "/":
        total = n1 / n2
        print(f"A Divisão de {n1} e {n2} é {total}")