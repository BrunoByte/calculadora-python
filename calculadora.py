def somar (a, b):
    return a + b

def subtrair ( a, b ):
    return a - b 

def multiplicar ( a, b ):
   return a * b

def dividir ( a, b):
    if b == 0:
        return "Erro: divisão por zero!"
    return a / b

def calculadora():
    print ("=== CALCULADORA ===")
    print ("1 - Somar ")
    print ("2 - Subtrair") 
    print ("3 - Multiplicar")
    print ("4 - Dividir")
    print ("0 - Sair")
    
    while True:
        opcao = input ("\nEscolha uma operação: ")
        if opcao == "0":
            print ("Encerrando") 
            break
        if opcao not in ["1", "2", "3", "4"]:
            print ("Opção invalida!") 
            continue
        
        a= float (input ("Digite o primeiro número: "))
        b= float ( input ("Digite o segundo número: "))
        
        if opcao =="1":
            print ( f"Resultado: {somar(a, b)}")
        elif opcao == "2":
            print (f"Resultado: {subtrair(a, b)}")
        elif opcao =="3":
            print (f"RESULTADO: {multiplicar(a, b)}")
        elif opcao =="4":
            print (f"Resultado: {dividir(a, b)}")
    
calculadora()