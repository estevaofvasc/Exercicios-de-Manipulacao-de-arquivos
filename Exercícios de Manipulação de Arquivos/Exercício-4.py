
nome = input("Digite o nome do aluno: ")
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))


media = (nota1 + nota2) / 2


if media >= 6:
    situacao = "Aprovado"
else:
    situacao = "Reprovado"

with open("alunos.txt", "a") as f:
    f.write(f"Nome: {nome}\n")
    f.write(f"Média: {media:.2f}\n")
    f.write(f"Situação: {situacao}\n")
    f.write("------------------------\n")

print("Dados salvos com sucesso no arquivo alunos.txt!")