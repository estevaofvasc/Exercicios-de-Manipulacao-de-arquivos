arquivo = "tabuada_9.txt"

with open(arquivo, "w") as f:
    f.write("Tabuada do 9\n")
    f.write("-----------------\n")
    
    for i in range(1, 11):
        resultado = 9 * i
        linha = f"9 x {i} = {resultado}\n"
        f.write(linha)

print("Tabuada do 9 salva com sucesso no arquivo tabuada_9.txt!")