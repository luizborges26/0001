def calcular_climatizacao_escola(largura, comprimento, num_alunos, horas_dia, preco_kwh, eh_inverter=True):
    # 1. Cálculo de área e potência necessária em BTUs
    area = largura * comprimento
    # Regra geral: 600 BTU por m² + 600 BTU por aluno/pessoa extra
    btu_necessario = (area * 600) + (num_alunos * 600)
    
    # 2. Estimativa de consumo elétrico (12.000 BTUs correspondem a aprox. 1.08 kW/h)
    potencia_kw = (btu_necessario / 12000) * 1.08
    
    # Aparelhos Inverter economizam cerca de 40% de energia
    if eh_inverter:
        potencia_kw *= 0.60

    # 3. Cálculo do consumo mensal (considerando mês com 22 dias letivos)
    dias_letivos = 22
    consumo_mensal_kwh = potencia_kw * horas_dia * dias_letivos
    custo_mensal = consumo_mensal_kwh * preco_kwh

    return {
        "area_m2": area,
        "btu_sugerido": round(btu_necessario, -2),
        "consumo_kwh": round(consumo_mensal_kwh, 2),
        "custo_rs": round(custo_mensal, 2)
    }

# --- PARÂMETROS DA SALA DE AULA ---
LARGURA = 7.0       # metros
COMPRIMENTO = 6.0   # metros
ALUNOS = 30         # quantidade de pessoas
HORAS_DIA = 6       # tempo do ar ligado por dia
TARIFA_KWH = 0.85   # preço do kWh da sua região (em R$)

# --- SIMULAÇÃO ---
inverter = calcular_climatizacao_escola(LARGURA, COMPRIMENTO, ALUNOS, HORAS_DIA, TARIFA_KWH, eh_inverter=True)
tradicional = calcular_climatizacao_escola(LARGURA, COMPRIMENTO, ALUNOS, HORAS_DIA, TARIFA_KWH, eh_inverter=False)

print("=== SIMULAÇÃO DE CUSTO E DIMENSIONAMENTO ESCOLAR ===")
print(f"Dimensão da sala: {inverter['area_m2']} m² | Cap. de alunos: {ALUNOS}")
print(f"Potência sugerida: {inverter['btu_sugerido']} BTUs\n")

print(f"• Ar-Condicionado Inverter:")
print(f"  Consumo: {inverter['consumo_kwh']} kWh/mês | Custo: R$ {inverter['custo_rs']}")

print(f"• Ar-Condicionado Convencional:")
print(f"  Consumo: {tradicional['consumo_kwh']} kWh/mês | Custo: R$ {tradicional['custo_rs']}")

economia = round(tradicional['custo_rs'] - inverter['custo_rs'], 2)
print(f"\nEconomia estimada ao usar Inverter: R$ {economia} por mês/sala.")
