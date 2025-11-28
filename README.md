# Análise Estatística: Teste t para População de Cidades Brasileiras

Este projeto realiza uma análise estatística comparativa da população de cidades entre as regiões **Sudeste** e **Nordeste** do Brasil utilizando o **teste t de Student**.

![Estatísticas Descritivas](images/estatisticas_descritivas.png)

## 📊 Objetivo

Verificar se existe diferença estatisticamente significativa entre as médias populacionais das cidades das regiões Sudeste e Nordeste do Brasil.

## 🛠️ Tecnologias Utilizadas

- **Python 3.x**
- **pandas** - Manipulação e análise de dados
- **scipy** - Teste estatístico (t-test)
- **matplotlib** - Visualização de dados
- **openpyxl** - Leitura de arquivos Excel

## 📋 Pré-requisitos

Instale as dependências necessárias:

```bash
pip install -r requeriments.txt
```

## 📂 Estrutura do Projeto

```
t-test-analysis/
│
├── main.py                              # Script principal de análise
├── requeriments.txt                     # Dependências do projeto
├── populacao cidades brasileiras.xlsx   # Dataset com população das cidades
└── README.md                            # Documentação do projeto
```

## 🚀 Como Executar

```bash
python main.py
```

## 📈 Análises Realizadas

### 1. Teste t de Student (Welch's t-test)
- **Hipótese nula (H0)**: As médias populacionais são iguais
- **Hipótese alternativa (H1)**: As médias populacionais são diferentes
- **Nível de significância**: α = 0.05
- **Variante utilizada**: `equal_var=False` (teste de Welch, não assume variâncias iguais)

### 2. Estatísticas Descritivas

- Média, mediana, desvio padrão
- Valores mínimo e máximo
- Quartis (25%, 50%, 75%)
- Contagem de cidades por região

### 3. Análise de Normalidade

Os gráficos Q-Q abaixo mostram os desvios da normalidade nas distribuições:

![Gráficos Q-Q](images/grafico_qq.png)

### 4. Visualizações Geradas

#### a) Boxplot com Escala Logarítmica
- Mostra a distribuição completa dos dados
- Usa escala log para lidar com outliers (megacidades)
- Permite visualizar a dispersão e mediana

#### b) Boxplot Filtrado
- Exclui cidades com mais de 1 milhão de habitantes
- Foca na distribuição das cidades pequenas e médias
- Facilita a comparação visual sem outliers extremos

#### c) Histogramas com Escala Logarítmica
- Comparação da distribuição de frequências
- Escala log no eixo x para melhor visualização
- Sobreposição de ambas as regiões

#### d) Gráfico de Barras: Média vs Mediana
- Comparação visual entre média e mediana de cada região
- Ajuda a identificar assimetria na distribuição
- Útil para entender o impacto de outliers

## 📊 Resultados do Teste

![Resultados do Teste t](images/resultados_teste.png)

## 🔍 Interpretação dos Resultados

![Interpretação e Limitações](images/interpretacao_limitacoes.png)

### Por que tantos outliers?

Os boxplots mostram muitos pontos fora das caixas devido à **alta variabilidade** na população das cidades brasileiras:

- **Cidades pequenas**: < 10.000 habitantes
- **Cidades médias**: 10.000 - 100.000 habitantes
- **Cidades grandes**: 100.000 - 1.000.000 habitantes
- **Metrópoles**: > 1.000.000 habitantes (São Paulo, Rio de Janeiro, etc.)

Esta distribuição é **assimétrica à direita** (right-skewed), comum em dados populacionais.

### Validade do Teste t

Apesar da assimetria:
- O teste de Welch é robusto para variâncias desiguais
- Com amostras grandes (centenas de cidades), o Teorema do Limite Central garante a validade
- A escala logarítmica ajuda na visualização, mas o teste usa dados originais

## 📊 Dataset

O arquivo `populacao cidades brasileiras.xlsx` deve conter:
- **Coluna `abbrev_state`**: Sigla do estado (UF)
- **Coluna `population`**: População da cidade

## 🤝 Contribuições

Contribuições são bem-vindas! Sinta-se à vontade para:
- Reportar bugs
- Sugerir melhorias
- Adicionar novas análises estatísticas

## 📝 Licença

Este projeto é de código aberto e está disponível sob a licença MIT.

---

**Autor**: Fernando Barreto  
**Data**: Novembro 2025
