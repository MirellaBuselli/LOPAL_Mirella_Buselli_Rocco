#Exmeplo 1
#Pode ser chamado de lista ou ARRAY

produtos = ["mouse", "teclado", "fone", "monitor"]

#Mostrando o valor pelo índice
print(produtos[1])

print(" ")

#Mostrando o último valor do índice
print(produtos[-1])

print(" ")

#Alterando o valor 
produtos[1] = "Webcan"
print(produtos[1])

print(produtos)

print(" ")

#Len()
quantidade = len(produtos)
print("A quantidade de valores no Array é:", quantidade)

print(" ")

#Len()-1
ultimo_indice = len(produtos) - 1
print(produtos[ultimo_indice]) # Monitor

print(" ")


#Duas formas de percorrer uma lista com for:

#Forma1- Direto no item (mais simples) - O for navega pelo Array e passa em cada posição do ÍNDICE
for produto in produtos:
    # O PRODUTO - Revela cada posição do índice
    print(produto)

    print(" ")

#Forma2- Com índice (quando precisa da posição) - Agora eu consigo ter acesso o conteudo e o índice
for i in range(len(produtos)):
    #mostra índice sozinho e o contéudo correspondente a este índice
    print(i, produtos[i])

print(" ")
    
#METODOS ESSENCIAIS 
#Listas têm funções embutidas chamadas métodos (usamos o ponto .)

#(APPEND-adiciona) Adicionando um valor ao array (final dele)
produtos.append("Teclado")
print(produtos)

print(" ")

#(REMOVE-tira) Remover um conteudo do array APONTANDOpara ele
produtos.remove("Webcan")
print(produtos)

print(" ")

#(POP-remove por posição e guarda o valor) Removo o conteudo do array pelo índice (posição)
fone = produtos.pop(1)
print(fone)
print(produtos)

print(produtos[1])

print(" ")

#(IN-verifica se existe um item) verificando se EXISTE conteudo x dentro do array
print("monitor" in produtos) #true
print("pudim" in produtos) #false

if "monitor" in produtos:
    produtos.remove("monitor")

print(produtos)

print(" ")

#(SORT-ordenar a lista) Organizar o array em ordem sequencial (Alfabédica ou Crescente)
#numeros
numeros = [34, 12, 8, 78, 32, 19]
print(numeros)

numeros.sort()
print(numeros)

print(" ")

#nomes
nomes = ["Felipe", "Marlon", "Daniel", "Celso"]
print(nomes)

nomes.sort()
print(nomes)
# o sort não organiza quando tem letras e numeros juntos!

print(" ")

#FATIAMENTO
#(Slicing) pegar um pedaço da lista de acordo com o índice
numero = [8, 12, 19, 32, 34, 78]

print(" ")

#defini o inicio e o fim
print(numero[2:4])
'''ou 
print(numero[3:6])
print(numero[3:5+1])- defini inicio e fim'''

print(" ")

#defini inicio mas não defini fim (vai pegar todas do número indicado até o final)
print(numero[4:])

print(" ")

#defini fim mas não defini o inicio (vai pegar todas do 0 até o final)
print(numero[:3])

print(" ")

#(Slicing-pegar um pedaço da lista de acordo com o índice)
#copiando pelo ÍNdice (fatiamento sem índice e nem fim)
numero = [8, 12, 19, 32, 34, 78]
copia_numero = numero [:]

print("Original: ", numero)
print("Cópia: ", copia_numero)

numero[1] = 14

print("Original: ", numero)
print("Cópia: ", copia_numero)

print(" ")

#com a extenção COPY
animais = ["tatu", "cachorro", "gato"]
copia_animais = animais.copy()
animais[0] = "Flamengo"

print("Original: ", animais)
print("Cópia: ", copia_animais)

print(" ")

#invertendo a lista 
dados = [1, 2, 3, 4, 5,]
print(dados[::-1])

print(" ")

#O método extend() adiciona todos os itens de outra lista ao final.
#Diferença entre append e extend:

lista = ["Notebook", "Mouse"]
# append adiciona a lista como UM item só
lista.append(["Teclado", "Monitor"])
print(lista)
# ["Notebook", "Mouse", ["Teclado", "Monitor"]] ← lista dentro de lista!

# extend adiciona cada item individualmente
lista = ["Notebook", "Mouse"]
lista.extend(["Teclado", "Monitor"])
print(lista)
# ["Notebook", "Mouse", "Teclado", "Monitor"] ← correto!

# Regra prática:

# ● Quer adicionar um item →
# .append()

# ● Quer unir duas listas →
# .extend()