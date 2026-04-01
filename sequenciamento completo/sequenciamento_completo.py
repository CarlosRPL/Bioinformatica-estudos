class Place:
    def __init__(self, col, lc, lin, ll):
        self.anterior = None
        self.val = 0
        self.col = col
        self.lc = lc
        self.lin = lin
        self.ll = ll

    def setVal(self, val):
        self.val = val

with open("input.txt", "r") as f:
    linhas = f.read().strip().splitlines()
    seq1 = linhas[0].strip().upper()
    seq2 = linhas[1].strip().upper()
    gap = int(linhas[2])
    mismatch = int(linhas[3])
    match = int(linhas[4])

lin = len(seq1) + 1
col = len(seq2) + 1
matriz = [[None] * col for _ in range(lin)]

for i in range(lin):
    for j in range(col):
        ll = seq1[i - 1] if i > 0 else "-"
        lc = seq2[j - 1] if j > 0 else "-"
        matriz[i][j] = Place(j, lc, i, ll)

for i in range(lin):
    for j in range(col):
        if i == 0 and j == 0:
            continue
        if i == 0:
            matriz[i][j].val = matriz[i][j - 1].val + gap
            matriz[i][j].anterior = matriz[i][j - 1]
            continue
        if j == 0:
            matriz[i][j].val = matriz[i - 1][j].val + gap
            matriz[i][j].anterior = matriz[i - 1][j]
            continue

        match_mismatch = match if seq1[i - 1] == seq2[j - 1] else mismatch
        diag = matriz[i - 1][j - 1].val + match_mismatch
        up = matriz[i - 1][j].val + gap
        left = matriz[i][j - 1].val + gap

        max_score = max(diag, up, left)
        matriz[i][j].val = max_score

        if max_score == diag:
            matriz[i][j].anterior = matriz[i - 1][j - 1]
        elif max_score == up:
            matriz[i][j].anterior = matriz[i - 1][j]
        else:
            matriz[i][j].anterior = matriz[i][j - 1]

max_val = float('-inf')
max_i = -1
j = col - 1
for i in range(lin):
    if matriz[i][j].val > max_val:
        max_val = matriz[i][j].val
        max_i = i

alinhamento_seq1 = []
alinhamento_seq2 = []
i = max_i

while i > 0 or j > 0:
    atual = matriz[i][j]
    anterior = atual.anterior

    if i > 0 and j > 0 and anterior == matriz[i - 1][j - 1]:
        alinhamento_seq1.append(atual.ll)
        alinhamento_seq2.append(atual.lc)
        i -= 1
        j -= 1
    elif i > 0 and anterior == matriz[i - 1][j]:
        alinhamento_seq1.append(atual.ll)
        alinhamento_seq2.append("-")
        i -= 1
    elif j > 0 and anterior == matriz[i][j - 1]:
        alinhamento_seq1.append("-")
        alinhamento_seq2.append(atual.lc)
        j -= 1
    else:
        break

alinhamento_seq1.reverse()
alinhamento_seq2.reverse()

saida = []
saida.append("\n-----------------------------------------------------------** matrix **")
header = "=========================================================== " + " ".join(seq2)
saida.append(header)
for i in range(1, lin):
    linha_valores = f"{seq1[i-1]} " + " ".join(f"{matriz[i][j].val:>3}" for j in range(1, col))
    saida.append(linha_valores)
saida.append("===========================================================")
saida.append(f"Score = {max_val}")
saida.append(f"** Match = {match} | mismatch = {mismatch} | Gap = {gap} **")
saida.append("-----------------------------------------------------------\n")
saida.append("Alinhamento\n")
saida.append(" ".join(alinhamento_seq1))
saida.append(" ".join(alinhamento_seq2))
saida.append("-----------------------------------------------------------")

print("\n".join(saida))
with open("output.txt", "w") as out:
    out.write("\n".join(saida))
