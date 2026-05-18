import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

plt.style.use('ggplot')

# Importar dataset
df = pd.read_csv("healthcare-dataset-stroke-data.csv")

print("Primeiras linhas do dataset:")
print(df.head())

print("\nInformações do dataset:")
print(df.info())

print("\nColunas:")
print(df.columns)

# Verificar valores nulos
print("\nValores nulos:")
print(df.isnull().sum())

# Remover valores nulos
df = df.dropna()

# Tabela de distribuição de frequência
frequencia_smoking = df['smoking_status'].value_counts()

frequencia_percentual = (
        df['smoking_status']
        .value_counts(normalize=True) * 100
)

tabela_frequencia = pd.DataFrame({
    'Frequência': frequencia_smoking,
    'Percentual (%)': frequencia_percentual.round(2)
})

print("\nTabela de Frequência - Status de Fumante")
print(tabela_frequencia)

# ------------------------
# Gráficos qualitativos
# ------------------------

plt.figure(figsize=(8, 5))
sns.countplot(data=df, x='gender')
plt.title('Distribuição por Gênero')
plt.xlabel('Gênero')
plt.ylabel('Quantidade')
plt.show()

plt.figure(figsize=(8, 5))
sns.countplot(data=df, x='smoking_status')
plt.title('Distribuição do Status de Fumante')
plt.xlabel('Status de Fumante')
plt.ylabel('Quantidade')
plt.xticks(rotation=20)
plt.show()

# ------------------------
# Gráficos quantitativos
# ------------------------

plt.figure(figsize=(8, 5))
plt.hist(df['age'], bins=20)
plt.title('Distribuição da Idade')
plt.xlabel('Idade')
plt.ylabel('Frequência')
plt.show()

plt.figure(figsize=(8, 5))
sns.boxplot(y=df['bmi'])
plt.title('Boxplot do IMC')
plt.show()

# Medidas de tendência central
print("\nMedidas de Tendência Central")

variaveis = ['age', 'bmi']

for coluna in variaveis:
    print(f"\nVariável: {coluna}")

    media = df[coluna].mean()
    mediana = df[coluna].median()
    moda = df[coluna].mode()[0]

    print(f"Média: {media:.2f}")
    print(f"Mediana: {mediana:.2f}")
    print(f"Moda: {moda:.2f}")

# Medidas de dispersão
print("\nMedidas de Dispersão")

for coluna in variaveis:
    print(f"\nVariável: {coluna}")

    amplitude = df[coluna].max() - df[coluna].min()
    variancia = df[coluna].var()
    desvio_padrao = df[coluna].std()

    print(f"Amplitude: {amplitude:.2f}")
    print(f"Variância: {variancia:.2f}")
    print(f"Desvio Padrão: {desvio_padrao:.2f}")

# Medidas separatrizes
print("\nMedidas Separatrizes")

for coluna in variaveis:
    print(f"\nVariável: {coluna}")

    q1 = df[coluna].quantile(0.25)
    q2 = df[coluna].quantile(0.50)
    q3 = df[coluna].quantile(0.75)

    p10 = df[coluna].quantile(0.10)
    p90 = df[coluna].quantile(0.90)

    print(f"Q1 (25%): {q1:.2f}")
    print(f"Q2 (50%): {q2:.2f}")
    print(f"Q3 (75%): {q3:.2f}")
    print(f"P10 (10%): {p10:.2f}")
    print(f"P90 (90%): {p90:.2f}")

print("\nAnálise concluída com sucesso!")