print (10+20)
print (1+1.2)
ori = 10
ras = 20
print(ori + ras )

#2 formas de iniciarr modo interativo
#1. chamando o interpretador (python)
#2 executando o script com a flag -1 (python - i app.py)
# dir - sem argumentos, retorrna a lista de nomes do escopo local atual
# com argumentos, retorna uma lista de atributos validos para o objeto
# help - invoca o sistema de ajuda integrrado
idade = 15
name = "Orinivik"
print (f"meu nome é {name} e tenho {idade}")
idade, name = (14, 'Guiherrme')
print (f"meu nome é {name} e tenho {idade} anos")
NUMERO_PI = 3.1415
primeroNomePessoa = "Rasnov"
PrimeiroNomePesosa = "Death"
primeiro_nome_pessoa = "Ruhr"
PRIMEIRO_NOME_PESSOA = "Rio"
#primeiro-nome-pessoa = "Oberon"
#PRIMEIRO-NOME-PESSOA = "Angel" 
preco = 10
preco_convertido = float(preco)
preco_dividido = preco/2
print(preco)
print(preco_convertido)
print(preco_dividido)

preco_inteiro = 5.8//2
print(preco_inteiro)

idade_ori ="13"
print(type(idade_ori))
idade_int = int (idade_ori)
print(type(idade_int))
a= float(input("Digite um numero"))
b= float(input("Digite outro numero"))
print(a+b)
print(type(a))

name = input("Write a name ")
palavra1 = "Roberto"
palavra2 = "Barbosa"
print(palavra1, palavra2)
print(palavra1, palavra2, end ="...\n")
print(palavra1, palavra2, sep ="#")