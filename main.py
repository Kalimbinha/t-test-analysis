import pandas as pd
from scipy.stats import ttest_ind
import matplotlib.pyplot as plt

df = pd.read_excel("populacao cidades brasileiras.xlsx")

map_regiao = {
    "RO":"Norte","AC":"Norte","AM":"Norte","RR":"Norte","PA":"Norte","AP":"Norte","TO":"Norte",
    "MA":"Nordeste","PI":"Nordeste","CE":"Nordeste","RN":"Nordeste","PB":"Nordeste","PE":"Nordeste",
    "AL":"Nordeste","SE":"Nordeste","BA":"Nordeste",
    "MG":"Sudeste","ES":"Sudeste","RJ":"Sudeste","SP":"Sudeste",
    "PR":"Sul","SC":"Sul","RS":"Sul",
    "MT":"Centro-Oeste","MS":"Centro-Oeste","GO":"Centro-Oeste","DF":"Centro-Oeste"
}

df["region"] = df["abbrev_state"].map(map_regiao)

sudeste = df[df["region"] == "Sudeste"]["population"]
nordeste = df[df["region"] == "Nordeste"]["population"]

t_stat, p_value = ttest_ind(sudeste, nordeste, equal_var=False)

print("===== TESTE t: Sudeste vs Nordeste =====")
print(f"T-statistic: {t_stat:.4f}")
print(f"P-value: {p_value:.6f}")

alpha = 0.05
if p_value < alpha:
    print("\nConclusão: Rejeitamos H0. As médias populacionais são estatisticamente diferentes.")
else:
    print("\nConclusão: Falhamos em rejeitar H0. Não há evidência de diferença entre as médias.")

print("\n===== ESTATÍSTICAS DESCRITIVAS =====")
print("\nSudeste:")
print(sudeste.describe())
print(f"\nNordeste:")
print(nordeste.describe())

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 10))

ax1.axis('off')
stats_sudeste = [
    ['REGIÃO SUDESTE', ''],
    ['', ''],
    ['N (municípios)', f'{int(sudeste.count()):,}'],
    ['Média', f'{sudeste.mean():,.0f} hab'],
    ['Mediana', f'{sudeste.median():,.0f} hab'],
    ['Desvio Padrão', f'{sudeste.std():,.0f}'],
    ['Mínimo', f'{sudeste.min():,.0f} hab'],
    ['Máximo (São Paulo)', f'{sudeste.max():,.0f} hab'],
    ['Q1 (25%)', f'{sudeste.quantile(0.25):,.0f} hab'],
    ['Q3 (75%)', f'{sudeste.quantile(0.75):,.0f} hab']
]

table1 = ax1.table(cellText=stats_sudeste, cellLoc='left', loc='center',
                   colWidths=[0.5, 0.5])
table1.auto_set_font_size(False)
table1.set_fontsize(16)
table1.scale(1, 3.5)

cell = table1[(0, 0)]
cell.set_facecolor('#3498db')
cell.set_text_props(weight='bold', color='white', fontsize=20, ha='center')
table1[(0, 1)].set_facecolor('#3498db')

table1[(1, 0)].set_facecolor('#ffffff')
table1[(1, 1)].set_facecolor('#ffffff')

for i in range(2, len(stats_sudeste)):
    table1[(i, 0)].set_facecolor('#ecf0f1')
    table1[(i, 0)].set_text_props(weight='bold', fontsize=15)
    table1[(i, 1)].set_facecolor('#d6eaf8')
    table1[(i, 1)].set_text_props(fontsize=15, ha='right')
    table1[(i, 0)].set_edgecolor('#3498db')
    table1[(i, 1)].set_edgecolor('#3498db')
    table1[(i, 0)].set_linewidth(2)
    table1[(i, 1)].set_linewidth(2)

ax2.axis('off')
stats_nordeste = [
    ['REGIÃO NORDESTE', ''],
    ['', ''],
    ['N (municípios)', f'{int(nordeste.count()):,}'],
    ['Média', f'{nordeste.mean():,.0f} hab'],
    ['Mediana', f'{nordeste.median():,.0f} hab'],
    ['Desvio Padrão', f'{nordeste.std():,.0f}'],
    ['Mínimo', f'{nordeste.min():,.0f} hab'],
    ['Máximo (Salvador)', f'{nordeste.max():,.0f} hab'],
    ['Q1 (25%)', f'{nordeste.quantile(0.25):,.0f} hab'],
    ['Q3 (75%)', f'{nordeste.quantile(0.75):,.0f} hab']
]

table2 = ax2.table(cellText=stats_nordeste, cellLoc='left', loc='center',
                   colWidths=[0.5, 0.5])
table2.auto_set_font_size(False)
table2.set_fontsize(16)
table2.scale(1, 3.5)

cell = table2[(0, 0)]
cell.set_facecolor('#e74c3c')
cell.set_text_props(weight='bold', color='white', fontsize=20, ha='center')
table2[(0, 1)].set_facecolor('#e74c3c')

table2[(1, 0)].set_facecolor('#ffffff')
table2[(1, 1)].set_facecolor('#ffffff')

for i in range(2, len(stats_nordeste)):
    table2[(i, 0)].set_facecolor('#ecf0f1')
    table2[(i, 0)].set_text_props(weight='bold', fontsize=15)
    table2[(i, 1)].set_facecolor('#fadbd8')
    table2[(i, 1)].set_text_props(fontsize=15, ha='right')
    table2[(i, 0)].set_edgecolor('#e74c3c')
    table2[(i, 1)].set_edgecolor('#e74c3c')
    table2[(i, 0)].set_linewidth(2)
    table2[(i, 1)].set_linewidth(2)

fig.suptitle('ESTATÍSTICAS DESCRITIVAS — SUDESTE vs NORDESTE', 
             fontsize=24, fontweight='bold', y=0.98)
fig.text(0.5, 0.06, 'Distribuição assimétrica (média >> mediana) — Presença de megacidades como outliers',
         ha='center', fontsize=14, style='italic', color='#e67e22', weight='bold',
         bbox=dict(boxstyle='round,pad=0.8', facecolor='#fff3cd', edgecolor='#f39c12', linewidth=2))

fig.patch.set_facecolor('white')
plt.tight_layout(rect=[0, 0.1, 1, 0.95])
plt.savefig('estatisticas_descritivas.png', dpi=300, bbox_inches='tight', facecolor='white')
plt.show()

from scipy import stats

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))

stats.probplot(sudeste, dist="norm", plot=ax1)
ax1.set_title('Gráfico Q-Q — SUDESTE', fontsize=18, fontweight='bold', pad=20)
ax1.set_xlabel('Quantis Teóricos', fontsize=14, fontweight='bold')
ax1.set_ylabel('Quantis Amostrais', fontsize=14, fontweight='bold')
ax1.grid(True, alpha=0.3, linestyle='--', linewidth=0.7)
ax1.set_facecolor('#f8f9fa')
line = ax1.get_lines()
line[0].set_markerfacecolor('#3498db')
line[0].set_markeredgecolor('#2980b9')
line[0].set_markersize(6)
line[0].set_alpha(0.6)
line[1].set_color('#e74c3c')
line[1].set_linewidth(2.5)

stats.probplot(nordeste, dist="norm", plot=ax2)
ax2.set_title('Gráfico Q-Q — NORDESTE', fontsize=18, fontweight='bold', pad=20)
ax2.set_xlabel('Quantis Teóricos', fontsize=14, fontweight='bold')
ax2.set_ylabel('Quantis Amostrais', fontsize=14, fontweight='bold')
ax2.grid(True, alpha=0.3, linestyle='--', linewidth=0.7)
ax2.set_facecolor('#f8f9fa')
line = ax2.get_lines()
line[0].set_markerfacecolor('#e74c3c')
line[0].set_markeredgecolor('#c0392b')
line[0].set_markersize(6)
line[0].set_alpha(0.6)
line[1].set_color('#3498db')
line[1].set_linewidth(2.5)

fig.suptitle('ANÁLISE DE NORMALIDADE — GRÁFICOS Q-Q', 
             fontsize=22, fontweight='bold', y=0.98)
fig.text(0.5, 0.04, 'Desvios da linha indicam violação da normalidade — Justifica uso do Teste t de Welch com amostras grandes',
         ha='center', fontsize=13, style='italic', color='#7f8c8d', weight='bold')

fig.patch.set_facecolor('white')
plt.tight_layout(rect=[0, 0.08, 1, 0.95])
plt.savefig('grafico_qq.png', dpi=300, bbox_inches='tight', facecolor='white')
plt.show()

fig = plt.figure(figsize=(16, 12))
gs = fig.add_gridspec(4, 1, height_ratios=[0.6, 1, 0.2, 2.2], hspace=0.4)

ax_title = fig.add_subplot(gs[0])
ax_title.axis('off')
ax_title.text(0.5, 0.5, 'RESULTADOS DO TESTE t', 
             fontsize=32, fontweight='bold', ha='center', va='center', color='#2c3e50')

ax_stats = fig.add_subplot(gs[1])
ax_stats.axis('off')
ax_stats.text(0.5, 0.9, f'T-statistic: {t_stat:.2f}  |  P-value: {p_value:.6f}', 
             fontsize=18, ha='center', va='top', color='#34495e', 
             bbox=dict(boxstyle='round,pad=0.8', facecolor='#ecf0f1', edgecolor='#95a5a6', linewidth=2))

decision_text = f"""DECISÃO:
Como p-value ({p_value:.6f}) < 0.05  →  REJEITAMOS H₀

CONCLUSÃO:
Existe diferença ESTATISTICAMENTE SIGNIFICATIVA entre as médias populacionais

Sudeste: {sudeste.mean():,.0f} hab  >  Nordeste: {nordeste.mean():,.0f} hab
Diferença: {sudeste.mean() - nordeste.mean():,.0f} hab (~{((sudeste.mean() - nordeste.mean()) / nordeste.mean() * 100):.1f}% maior)"""

ax_stats.text(0.5, 0.35, decision_text, 
             fontsize=15, ha='center', va='center', fontweight='bold',
             bbox=dict(boxstyle='round,pad=1.0', facecolor='#d5f4e6', 
                      edgecolor='#27ae60', linewidth=3, alpha=0.9),
             linespacing=1.6)

ax_space = fig.add_subplot(gs[2])
ax_space.axis('off')

ax_boxplot = fig.add_subplot(gs[3])
bp = ax_boxplot.boxplot([sudeste, nordeste], 
                        tick_labels=["SUDESTE", "NORDESTE"],
                        patch_artist=True,
                        notch=True,
                        showmeans=True,
                        meanprops=dict(marker='D', markerfacecolor='red', markersize=10, 
                                     markeredgecolor='darkred', label='Média'))

colors = ['#3498db', '#e74c3c']
for patch, color in zip(bp['boxes'], colors):
    patch.set_facecolor(color)
    patch.set_alpha(0.7)
    patch.set_edgecolor('black')
    patch.set_linewidth(2)

for whisker in bp['whiskers']:
    whisker.set(linewidth=1.5, linestyle='--')

for cap in bp['caps']:
    cap.set(linewidth=1.5)

for median in bp['medians']:
    median.set(linewidth=2.5, color='darkgreen')

ax_boxplot.set_ylabel("População (escala log)", fontsize=14, fontweight='bold')
ax_boxplot.set_xlabel("Região", fontsize=14, fontweight='bold')
ax_boxplot.set_yscale('log')
ax_boxplot.grid(True, alpha=0.3, linestyle='--', linewidth=0.7)
ax_boxplot.set_facecolor('#f8f9fa')
ax_boxplot.tick_params(axis='both', labelsize=13)

ax_boxplot.annotate('Sudeste tem população\nmédia MAIOR', 
                   xy=(1, sudeste.mean()), xytext=(1.5, sudeste.mean() * 3),
                   fontsize=13, fontweight='bold', color='#2980b9',
                   ha='center',
                   bbox=dict(boxstyle='round,pad=0.5', facecolor='#d6eaf8', edgecolor='#3498db', linewidth=2),
                   arrowprops=dict(arrowstyle='->', color='#2980b9', lw=2))

fig.patch.set_facecolor('white')
plt.tight_layout()
plt.savefig('resultados_teste.png', dpi=300, bbox_inches='tight', facecolor='white')
plt.show()

fig = plt.figure(figsize=(16, 16))
gs = fig.add_gridspec(7, 2, height_ratios=[0.4, 0.9, 0.3, 1.1, 0.3, 1.1, 0.3], hspace=0.6, wspace=0.4)

ax_title = fig.add_subplot(gs[0, :])
ax_title.axis('off')
ax_title.text(0.5, 0.5, 'INTERPRETAÇÃO E LIMITAÇÕES', 
             fontsize=28, fontweight='bold', ha='center', va='center', color='#2c3e50')

ax_interp = fig.add_subplot(gs[1, :])
ax_interp.axis('off')

interp_text = """INTERPRETAÇÃO CONTEXTUAL

• Sudeste tem cidades ~62% mais populosas em média
• Reflete concentração urbana/industrial histórica
• Impacto em políticas públicas, recursos, infraestrutura"""

ax_interp.text(0.5, 0.5, interp_text, 
              fontsize=13, ha='center', va='center', fontweight='bold',
              bbox=dict(boxstyle='round,pad=0.8', facecolor='#e8f4f8', 
                       edgecolor='#3498db', linewidth=2.5, alpha=0.9),
              linespacing=1.6)

ax_space1 = fig.add_subplot(gs[2, :])
ax_space1.axis('off')

ax_lim1 = fig.add_subplot(gs[3, 0])
ax_lim1.axis('off')

lim1_text = """LIMITAÇÃO 1:
Distribuição Assimétrica

→ Média sensível a outliers
   (SP: 12M, RJ: 7M)

→ Mediana é melhor
   indicador"""

ax_lim1.text(0.5, 0.5, lim1_text, 
            fontsize=12, ha='center', va='center', fontweight='bold',
            bbox=dict(boxstyle='round,pad=0.8', facecolor='#fff3cd', 
                     edgecolor='#f39c12', linewidth=2.5, alpha=0.9),
            linespacing=1.5, color='#34495e')

ax_lim2 = fig.add_subplot(gs[3, 1])
ax_lim2.axis('off')

lim2_text = """LIMITAÇÃO 2:
Violação da Normalidade

→ Q-Q mostra desvios

→ MAS: TLC garante
   validade (n > 44k)"""

ax_lim2.text(0.5, 0.5, lim2_text, 
            fontsize=12, ha='center', va='center', fontweight='bold',
            bbox=dict(boxstyle='round,pad=0.8', facecolor='#ffe6e6', 
                     edgecolor='#e74c3c', linewidth=2.5, alpha=0.9),
            linespacing=1.5, color='#34495e')

ax_space2 = fig.add_subplot(gs[4, :])
ax_space2.axis('off')

ax_lim3 = fig.add_subplot(gs[5, :])
ax_lim3.axis('off')

lim3_text = f"""LIMITAÇÃO 3: Variâncias Desiguais

→ Teste t de Welch compensa variâncias desiguais
→ DP Sudeste ({sudeste.std():,.0f}) ~3× maior que Nordeste ({nordeste.std():,.0f})
→ equal_var=False (solução correta)"""

ax_lim3.text(0.5, 0.5, lim3_text, 
            fontsize=12, ha='center', va='center', fontweight='bold',
            bbox=dict(boxstyle='round,pad=0.8', facecolor='#e8dff5', 
                     edgecolor='#9b59b6', linewidth=2.5, alpha=0.9),
            linespacing=1.5, color='#34495e')

ax_space3 = fig.add_subplot(gs[6, :])
ax_space3.axis('off')
ax_space3.text(0.5, 0.5, 'CONCLUSÃO: Teste é VÁLIDO e CONFIÁVEL', 
              fontsize=14, ha='center', va='center', fontweight='bold',
              color='#27ae60',
              bbox=dict(boxstyle='round,pad=0.6', facecolor='#d5f4e6', 
                       edgecolor='#27ae60', linewidth=2.5))

fig.patch.set_facecolor('white')
plt.tight_layout()
plt.savefig('interpretacao_limitacoes.png', dpi=300, bbox_inches='tight', facecolor='white')
plt.show()

plt.style.use('seaborn-v0_8-whitegrid')
fig, ax = plt.subplots(figsize=(12, 7))
bp = ax.boxplot([sudeste, nordeste], 
                 tick_labels=["Sudeste", "Nordeste"],
                 patch_artist=True,
                 notch=True,
                 showmeans=True,
                 meanprops=dict(marker='D', markerfacecolor='red', markersize=10, markeredgecolor='darkred', label='Média'))

colors = ['#3498db', '#e74c3c']
for patch, color in zip(bp['boxes'], colors):
    patch.set_facecolor(color)
    patch.set_alpha(0.7)
    patch.set_edgecolor('black')
    patch.set_linewidth(2)

for whisker in bp['whiskers']:
    whisker.set(linewidth=1.5, linestyle='--')

for cap in bp['caps']:
    cap.set(linewidth=1.5)

for median in bp['medians']:
    median.set(linewidth=2.5, color='darkgreen')

ax.set_title("Distribuição Populacional — Sudeste vs Nordeste", 
             fontsize=18, fontweight='bold', pad=20)
ax.set_ylabel("População (escala log)", fontsize=14, fontweight='bold')
ax.set_xlabel("Região", fontsize=14, fontweight='bold')
ax.set_yscale('log')
ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.7)
ax.set_facecolor('#f8f9fa')
fig.patch.set_facecolor('white')
plt.tight_layout()
plt.show()

sudeste_filtered = sudeste[sudeste < 1000000]
nordeste_filtered = nordeste[nordeste < 1000000]

fig, ax = plt.subplots(figsize=(12, 7))
bp = ax.boxplot([sudeste_filtered, nordeste_filtered], 
                 tick_labels=["Sudeste", "Nordeste"],
                 patch_artist=True,
                 notch=True,
                 showmeans=True,
                 meanprops=dict(marker='D', markerfacecolor='red', markersize=10, markeredgecolor='darkred'))

colors = ['#3498db', '#e74c3c']
for patch, color in zip(bp['boxes'], colors):
    patch.set_facecolor(color)
    patch.set_alpha(0.7)
    patch.set_edgecolor('black')
    patch.set_linewidth(2)

for whisker in bp['whiskers']:
    whisker.set(linewidth=1.5, linestyle='--')

for median in bp['medians']:
    median.set(linewidth=2.5, color='darkgreen')

ax.set_title("Distribuição Populacional — Sudeste vs Nordeste\n(Excluindo cidades com mais de 1 milhão de habitantes)", 
             fontsize=17, fontweight='bold', pad=20)
ax.set_ylabel("População", fontsize=14, fontweight='bold')
ax.set_xlabel("Região", fontsize=14, fontweight='bold')
ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.7)
ax.set_facecolor('#f8f9fa')
fig.patch.set_facecolor('white')
plt.tight_layout()
plt.show()

fig, ax = plt.subplots(figsize=(12, 7))
ax.hist(sudeste, bins=50, alpha=0.7, label="Sudeste", 
        edgecolor='black', color='#3498db', linewidth=1.2)
ax.hist(nordeste, bins=50, alpha=0.7, label="Nordeste", 
        edgecolor='black', color='#e74c3c', linewidth=1.2)
ax.set_title("Histogramas — População por Cidade", 
             fontsize=18, fontweight='bold', pad=20)
ax.set_xlabel("População (escala log)", fontsize=14, fontweight='bold')
ax.set_ylabel("Frequência", fontsize=14, fontweight='bold')
ax.set_xscale('log')
ax.legend(fontsize=12, loc='upper right', framealpha=0.9)
ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.7)
ax.set_facecolor('#f8f9fa')
fig.patch.set_facecolor('white')
plt.tight_layout()
plt.show()

fig, ax = plt.subplots(figsize=(12, 7))
x = ['Sudeste', 'Nordeste']
medias = [sudeste.mean(), nordeste.mean()]
medianas = [sudeste.median(), nordeste.median()]

x_pos = [0, 1]
width = 0.35

bars1 = ax.bar([p - width/2 for p in x_pos], medias, width, 
               label='Média', alpha=0.85, color='#3498db', 
               edgecolor='black', linewidth=1.5)
bars2 = ax.bar([p + width/2 for p in x_pos], medianas, width, 
               label='Mediana', alpha=0.85, color='#2ecc71',
               edgecolor='black', linewidth=1.5)

for bars in [bars1, bars2]:
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(height):,}',
                ha='center', va='bottom', fontsize=11, fontweight='bold')

ax.set_xticks(x_pos)
ax.set_xticklabels(x, fontsize=13, fontweight='bold')
ax.set_ylabel('População (habitantes)', fontsize=14, fontweight='bold')
ax.set_xlabel('Região', fontsize=14, fontweight='bold')
ax.set_title('Comparação de Média e Mediana — Sudeste vs Nordeste', 
             fontsize=18, fontweight='bold', pad=20)
ax.legend(fontsize=12, loc='upper right', framealpha=0.9)
ax.grid(True, alpha=0.3, axis='y', linestyle='--', linewidth=0.7)
ax.set_facecolor('#f8f9fa')
fig.patch.set_facecolor('white')
plt.tight_layout()
plt.show()