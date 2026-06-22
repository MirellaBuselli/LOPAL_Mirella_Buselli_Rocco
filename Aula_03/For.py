#For(Para)- esse não funciona com numeros!!!
palavra = "SENAI"

for letra in palavra:
   print("Letra a letra: ", letra) 

#Função range() no for- só funciona com os numero!!!
'''Conta de 1 até 4(O úçtimo numero do range é ignorado/excluido!)
O range tem a função de navegar/passar de um numero e chegar ATÉ o outro (na estrutura abaixo, PARA 1 ANTES)'''
for numero in range(1,5):
   print("Número de 1 até 4: ", numero)

# Começando da posição 0
for numero2 in range(5):
   print("Número de 0 até 4: ", numero2)

#Sintaxe completa do range: range(inicio, fim, passo)- não é obrigatorio fazer assim!
for numero3 in range(0,11,2):
   print("Mostrando de 2 em 2: ", numero3)

# exemplo igual de cima mas ao contrario (passo negativo)
for numero4 in range(10,-1,-2):
   print("Mostrando do 10 até o 0: ", numero4)