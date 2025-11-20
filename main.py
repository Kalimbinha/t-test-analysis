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

plt.figure(figsize=(8,6))
plt.boxplot([sudeste, nordeste], labels=["Sudeste", "Nordeste"])
plt.title("Distribuição Populacional — Sudeste vs Nordeste")
plt.ylabel("População (escala log)")
plt.yscale('log')
plt.grid(True, alpha=0.3)
plt.show()

sudeste_filtered = sudeste[sudeste < 1000000]
nordeste_filtered = nordeste[nordeste < 1000000]

plt.figure(figsize=(8,6))
plt.boxplot([sudeste_filtered, nordeste_filtered], labels=["Sudeste", "Nordeste"])
plt.title("Distribuição Populacional — Sudeste vs Nordeste\n(Excluindo cidades com mais de 1 milhão de habitantes)")
plt.ylabel("População")
plt.grid(True, alpha=0.3)
plt.show()
plt.figure(figsize=(10,6))
plt.hist(sudeste, bins=50, alpha=0.6, label="Sudeste", edgecolor='black')
plt.hist(nordeste, bins=50, alpha=0.6, label="Nordeste", edgecolor='black')
plt.title("Histogramas — População por Cidade")
plt.xlabel("População (escala log)")
plt.ylabel("Frequência")
plt.xscale('log')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()
plt.figure(figsize=(10,6))
x = ['Sudeste', 'Nordeste']
medias = [sudeste.mean(), nordeste.mean()]
medianas = [sudeste.median(), nordeste.median()]

x_pos = [0, 1]
width = 0.35

plt.bar([p - width/2 for p in x_pos], medias, width, label='Média', alpha=0.8)
plt.bar([p + width/2 for p in x_pos], medianas, width, label='Mediana', alpha=0.8)
plt.xticks(x_pos, x)
plt.ylabel('População')
plt.title('Comparação de Média e Mediana — Sudeste vs Nordeste')
plt.legend()
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.show()