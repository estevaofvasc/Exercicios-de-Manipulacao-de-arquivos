
num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))


soma = num1 + num2
subtracao = num1 - num2
multiplicacao = num1 * num2

if num2 != 0:
    divisao = num1 / num2
else:
    divisao = "Não é possível dividir por zero"

with open("calculadora.txt", "a") as f:
    f.write("---- Cálculo ----\n")
    f.write(f"Números: {num1} e {num2}\n")
    f.write(f"Soma: {soma}\n")
    f.write(f"Subtração: {subtracao}\n")
    f.write(f"Multiplicação: {multiplicacao}\n")
    f.write(f"Divisão: {divisao}\n")
    f.write("-----------------\n\n")

print("Resultados salvos no arquivo calculadora.txt!")