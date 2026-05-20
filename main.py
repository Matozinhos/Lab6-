from conta import Conta
from os import *

print("Criando sua conta: ")
nome = input("Informe seu nome: ")
telefone = input("Informe seu telefone: ")
cpf = int(input("Informe seu CPF: "))


ContaUsando : Conta
ContaUsando = Conta(nome, telefone, cpf)

while True: 
    system("cls")
    print("Voce deseja: ")
    print("1. Sacar")
    print("2. Depositar")
    print("3. CalcularRendimento")
    print("4. Mostrar Saldo")
    inf= int(input(""))

    match inf:
        case 1:
            numsaque = int(input("Deseja sacar quanto? "))
            print(f"Você sacou {ContaUsando.saca(numsaque)}")
        case 2 :
            numdeposita = int(input("Deseja depositar qunato? "))
            print(f"Voce depositou {ContaUsando.deposita(numdeposita)}")
        case 3 :
            print(f"Sua Conta Rendeu: {ContaUsando.calcula_rendimento()}")
        case 4 : 
            print(f"Voce tem na sua conta: {ContaUsando.saldo}")
        case _ : 
            print("Inválido")
    
    print("Voce Deseja: ")
    print("1. Continuar")
    print("2. Sair")
    inf = int(input(""))

    if inf == 1: 
        pass
    else: break