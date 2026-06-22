#Dicionário/Matriz(Orientação ao Objeto)

tabela = {"Alface":6.00, "Batata":3.00, "Tomate":4.00, "Feijão":8.00}
print(tabela)

#Mostra o VALOR do produto selecionado
print(tabela["Alface"])

#Alteração de VALOR
tabela["Batata"] = 2.50
print(tabela["Batata"])

#Quando não existi uma CHAVE e um VALOR e você preenche ele INSERE ao final do dicionário 
tabela["Cebola"] = 5.50
print(tabela)

#Acesso a uma CHAVE inexistente
#print(tabela["Manga"])

#Verificação da existência de uma CHAVE
print("Manga" in tabela)
print("Cebola" in tabela)

#Obtenção de uma lista de CHAVES e VALORES
print(tabela.keys())
print(tabela.values())

print(" ")

#Obtenção do preço com dicionário
while True:
    print(tabela.keys())
    produto = input("Digite um nome de produto para ter acesso ao valor(sair para encerrar): ")

    if produto == "sair":
        print("Obrigado por acessar a quitanda do SENAI!")
        break
    if produto in tabela:
        #Separa com vírgula
        print("O produto selecionado existe na tabela é o valor: ", tabela[produto])
        #Com F STRING
        print(f"O produto selecionado existe na tabela é o valor: {tabela[produto]}")
        #Com o %
        print("O produto selecionado existe na tabela é o valor:%.2f" %(tabela[produto]))
    else:
        print("Produto não encontrado!")

#Exclusão de uma associação do dicionário.
del tabela["Cebola"]
print(tabela)

