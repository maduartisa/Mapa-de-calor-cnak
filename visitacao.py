import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ============================
# 1. Carregar dados
# ============================
# O arquivo disponível no workspace é CSV.
try:
    df = pd.read_csv('mapa_calor_CNAK_v3.CSV', sep=';', encoding='utf-8')
except (FileNotFoundError, UnicodeDecodeError):
    df = pd.read_csv('mapa_calor_CNAK_v3.CSV', sep=';', encoding='latin1')

# extrair hora
df['Hora'] = df['Horario'].str.split(':').str[0].astype(int)

# ============================
# 2. Focar nas áreas principais
# ============================
areas_prioritarias = ['Sala', 'Corredor', 'Recepcao']
df = df[df['Area'].isin(areas_prioritarias)]

# ============================
# 3. Agrupar visitas por hora
# ============================
serie = df.groupby('Hora')['Qtd_Visitas'].sum()

serie = serie.reset_index()

# ============================
# 4. Ajuste polinomial (grau 3)
# ============================
grau = 3

coef = np.polyfit(serie['Hora'], serie['Qtd_Visitas'], grau)
poly = np.poly1d(coef)

print("\nFunção polinomial:")
print(poly)

# ============================
# 5. Gráfico
# ============================
plt.figure(figsize=(10,6))

# dados reais
plt.scatter(serie['Hora'], serie['Qtd_Visitas'], label='Dados reais')

# curva ajustada
x = np.linspace(0, 23, 100)
y = poly(x)

plt.plot(x, y, color='red', label='Polinômio grau 3')

plt.xlabel('Hora do dia')
plt.ylabel('Visitação')
plt.title('Visitação ao longo do dia (CNAK)')
plt.legend()
plt.grid()

plt.show()