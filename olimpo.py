import pandas as pd
import matplotlib.pyplot as plt

def calcular_dados_cidades():
    # Exemplo de dados fictícios para cidades de Portugal
    dados = {
        'Cidade': ['Lisboa', 'Porto', 'Coimbra', 'Faro', 'Braga'],
        'População': [504718, 231962, 143396, 118000, 193333],
        'Área (km²)': [100.05, 41.42, 319.4, 202.57, 183.4]
    }

    # Criar um DataFrame
    df = pd.DataFrame(dados)

    # Calcular densidade populacional
    df['Densidade Populacional (hab/km²)'] = df['População'] / df['Área (km²)']

    # Identificar a cidade com maior população
    cidade_maior_populacao = df.loc[df['População'].idxmax()]
    print(f"Cidade com maior população: {cidade_maior_populacao['Cidade']} ({cidade_maior_populacao['População']} habitantes)")

    # Projeção de crescimento populacional de 2025 até 2030 (taxa de crescimento anual de 2%)
    taxa_crescimento = 0.02
    anos_projecao = 2030 - 2025
    df['População Projetada (2030)'] = df['População'] * ((1 + taxa_crescimento) ** anos_projecao)

    # Exibir os dados
    print(df)

    # Gerar gráfico
    plt.figure(figsize=(10, 6))
    plt.bar(df['Cidade'], df['População Projetada (2030)'], color='green')
    plt.title('Projeção Populacional das Cidades de Portugal até 2030')
    plt.xlabel('Cidade')
    plt.ylabel('População Projetada (2030)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    calcular_dados_cidades()