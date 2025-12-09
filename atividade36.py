#O sistema será Aprovado se todas as notas forem ≥ 7.
# Se pelo menos uma for menor que 5, exiba “Reprovado”.
# Caso contrário, exiba “Necessita melhorias”.

usabilidade = float(input("Not de usabilidade: "))
desempenho = float(input("Not de desempenho: "))
seguranca = float(input("Not de segurança: "))
if usabilidade >= 7 and desempenho >= 7 and seguranca >= 7:
    print("é aprovado.")
elif usabilidade < 5 or desempenho < 5 or seguranca < 5:
    print("é reprovado.")
else:
    print("é necessita melhorias.")