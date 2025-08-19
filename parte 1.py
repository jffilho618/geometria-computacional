# =========================
# Constantes do problema (usando sistema de matriz)
# =========================
# (linha, coluna)
PONTO_INICIAL = (0, 0)      # ### MUDANÇA ### Canto superior esquerdo
PONTO_FINAL = (999, 999)    # ### MUDANÇA ### Canto inferior direito
QUANTIDADE_CIRCULOS = 10
RAIO = 110

# =========================
# Importações
# =========================
import random
import math
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

# =========================
# Função de checagem de colisão (NENHUMA MUDANÇA NECESSÁRIA)
# =========================
def colide(novo, existentes, r):
    """Retorna True se o novo círculo colide com algum já existente."""
    for c_existente in existentes:
        # A fórmula da distância funciona da mesma forma
        dist = math.sqrt((novo[0] - c_existente[0])**2 + (novo[1] - c_existente[1])**2)
        if dist < 2 * r:
            return True
    return False

# =========================
# Geração dos círculos
# =========================
centros = []
tentativas = 0
MAX_TENTATIVAS = 5000

while len(centros) < QUANTIDADE_CIRCULOS and tentativas < MAX_TENTATIVAS:
    tentativas += 1
    # Para clareza, podemos chamar as variáveis de 'linha' e 'coluna'
    # PONTO_FINAL[1] é a coluna máxima (999)
    # PONTO_FINAL[0] é a linha máxima (999)
    coluna = random.uniform(RAIO, PONTO_FINAL[1] - RAIO)
    linha = random.uniform(RAIO, PONTO_FINAL[0] - RAIO)
    novo = (linha, coluna)

    if not colide(novo, centros, RAIO):
        centros.append(novo)

if len(centros) < QUANTIDADE_CIRCULOS:
    print("⚠ Não foi possível posicionar todos os círculos sem colisão.")

# =========================
# Plotagem
# =========================
fig, ax = plt.subplots()
ax.set_aspect('equal')

# Define os limites do gráfico
ax.set_xlim(0, PONTO_FINAL[1]) # Limite X (colunas) de 0 a 999

# ### MUDANÇA CRUCIAL ###
# Invertemos o eixo Y para que 0 fique no topo e 999 na base, como uma matriz.
ax.set_ylim(PONTO_FINAL[0], 0)

# Remove valores dos eixos
ax.set_xticks([])
ax.set_yticks([])

# Ponto inicial (verde) e final (vermelho)
# Agora plotamos as coordenadas diretamente
ax.plot(PONTO_INICIAL[1], PONTO_INICIAL[0], 'go', markersize=10, label='Início') # (coluna, linha)
ax.plot(PONTO_FINAL[1], PONTO_FINAL[0], 'ro', markersize=10, label='Fim')       # (coluna, linha)

# ### MUDANÇA ### Adiciona coordenadas de forma direta e mais simples
# Os textos agora correspondem aos dados reais dos pontos
ax.text(PONTO_INICIAL[1] - 20, PONTO_INICIAL[0], "(0,0)", fontsize=10, color='green', ha='right', va='center')
ax.text(PONTO_FINAL[1] + 20, PONTO_FINAL[0], "(999,999)", fontsize=10, color='red', ha='left', va='center')

# Desenha os círculos
for (linha, coluna) in centros:
    # Circle espera (x, y), que para nós é (coluna, linha)
    circ = Circle((coluna, linha), RAIO, fill=True, alpha=0.3, edgecolor='black')
    ax.add_patch(circ)

# Legenda fora do domínio
ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.05), ncol=2)

ax.set_title("Obstáculos circulares (Sistema de Matriz)")

plt.show()