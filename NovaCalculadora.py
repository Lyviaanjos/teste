a = int(input("Digite o preimeiro número: "))
b = int(input("Digite o segundo número: "))

def menu():
    while True:
        print("Selecione a operação abaixo: \n" \
        "1- soma \n" \
        "2- subtração \n" \
        "3- Multiplicação \n" \
        "4- Divisão \n" \
        "5- Sair")
        opção = int(input("Selecione uma operação; "))

        if opção == 1:
            return 0
        if opção == 2:
            return 0
        elif opção == 3:
            return 0
        elif opção == 4:
            return 0
        elif opção == 5:
            break
        else:
            print("opção invãlida")

def soma(a, b):
    #print(f' A soma é {a + b})')
    print(f'A soma de {a} mais {b} é {a+b}')

def subtração(a, b):
    print(f'A subtração de {a} menos {b} é {a - b}')

def multiplicação(a, b):
    print(f'O resultado de {a} vezes {b} é {a * b}')

def divisão(a, b):
    print(f'O resultado de {a} dividido por {b} é {a / b}')
    
menu()        
