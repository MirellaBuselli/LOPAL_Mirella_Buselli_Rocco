#Exemplo1 
valor1 = int(input("Digite o primeiro valor: "))

valor2 = int(input("Digite o segundo valor: "))

#
def somar (batman,robin):
    soma = batman + robin
    print("O valor da soma é: ", soma)

somar(valor1, valor2)

# Essa função vai executar o cálculo e DEVOLVER O VALOR (como assim?)
def subtracao (sub, tracao):
    resultado = sub - tracao
    return resultado 

#subtracao (valor1, valor2)

print("O resultado da subtração é: ", subtracao (valor1, valor2))
