numero1=input("Digite o primeiro número: ")
numero2=input("Digite o segundo número: ")
numero3=input("Digite o terceiro número: ")
numero4=input("Digite o quarto número: ")
numero5=input("Digite o quinto número: ")
maior=numero1
if numero2 > maior:
    maior=numero2
if numero3 > maior:
    maior=numero3
if numero4 > maior:
    maior=numero4
if numero5 > maior:
    maior=numero5
print(f"O maior número é: {maior}")