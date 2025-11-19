dados_alunos = {}
while True:
    try:
        N = int(input("Quantos alunos serão cadastrados? ").strip())
        if N <= 0:
            print("Digite um número inteiro positivo.")
            continue
        break
    except ValueError:
        print("Entrada inválida. Digite um número inteiro.")

def ler_nota(prompt):
    while True:
        try:
            nota = float(input(prompt).strip())
            if 0 <= nota <= 100:  
                return nota
            else:
                print("Nota deve estar entre 0 e 100.")
        except ValueError:
            print("Nota inválida. Digite um número (ex: 7.5).")
for i in range(N):
    print(f"\n--- Cadastro do {i+1}º aluno ---")
    nome_original = input("Nome do aluno: ").strip()
    nome = nome_original
    sufixo = 2
    while nome in dados_alunos:
        nome = f"{nome_original} ({sufixo})"
        sufixo += 1

    n1 = ler_nota("Nota N1: ")
    n2 = ler_nota("Nota N2: ")
    dados_alunos[nome] = [n1, n2]
print("\n" + "="*50)
print("RESULTADOS FINAIS")
print("="*50)

for nome in sorted(dados_alunos.keys()):
    n1, n2 = dados_alunos[nome]
    media = (n1 + n2) / 2
    if media >= 60:
        situacao = "Aprovado"
    elif media < 30:
        situacao = "Reprovado"
    else:
        situacao = "Sub"

    print(f"\nAluno: {nome}")
    print(f"Notas: N1 = {n1:.1f}, N2 = {n2:.1f}")
    print(f"Média: {media:.1f}")
    print(f"Situação: {situacao}")
    print("-" * 30)
print("\nFim do relatório!")