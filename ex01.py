# INSS

print ("-------CALCULO INSS-------")
nome = (input("Digite seu nome: ")).upper() #.lower()
salario = float(input("Digite seu salário: ").replace(',','.'))

if salario >= 3000:
    inss = salario  * 0.11
    
elif salario >= 2000:
    inss = salario  * 0.09
    
elif salario < 2000:
    inss = salario  * 0.08

 # Vale Transporte

if salario >= 2000:
    vale = salario * 0.06
else:
    vale = salario * 0.05

# Bônus

if salario >= 3000:
    bonus = 300
else: 
    bonus = 200

# Cargo

if salario >= 3000:
    cargo = "Acionista"
elif salario >= 2000:
    cargo = "Gerente"
else:
    cargo = "Vendedor"

# Salário Líquido

salarioLiquido = salario - (inss + vale) + bonus

# Saídas:

print(f"Nome: {nome}")
print(f"Salário: {salario:.2f}".replace('.',','))
print(f"INSS: {inss:.2f}".replace('.',','))
print(f"Vale Transporte: {vale:.2f}".replace('.',','))
print(f"Bônus: {bonus}")
print(f"Cargo: {cargo}")
print(f"Salário Líquido: {salarioLiquido:.2f}".replace('.',','))
    

