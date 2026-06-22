#While(Enquanto)
contador = 1

while contador <= 3:
    print(contador)

    contador = contador + 1

#maneira correta para fazer o loop infinito!
'''while True: 
    print("Essa aula é muito legal!")'''

#while com condição diferente! 
nota = 0 

while nota >= 0: 
    nota = int(input("Digite sua nota: "))

    if nota >= 7:
        print("Você está na média do SESI!")
    else:
        print("Você está abaixo da média, RECUPERAÇÃO!")
print("Sai do while, FIM(Você digitou valor negativo!)")

#como para o while com o loop infinito!- BREAK
while True:
    idade = int(input("Digite sua idade: "))

    if idade < 0:
        print("Você digitou idade negativa, tchau!") 
        break

    print("Sua idade é: ", idade)
