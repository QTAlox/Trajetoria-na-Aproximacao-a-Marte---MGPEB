# =============================================================================
# MGPEB – Módulo de Gerenciamento de Pouso e Estabilização de Base
# Missão Aurora Siger – Colônia em Marte
# =============================================================================


# -----------------------------------------------------------------------------
# DADOS DOS MÓDULOS
# Cada módulo é um dicionário com os atributos operacionais de pouso.
# -----------------------------------------------------------------------------

modulos = [
    {
        "nome": "HAB-01",
        "tipo": "Habitação",
        "prioridade": 1,
        "combustivel": 65,
        "massa": 18.5,
        "criticidade": "ALTA",
        "horario_orbita": 8,
        "sensor_ok": True,
        "area_livre": True,
        "atm_ok": True,
    },
    {
        "nome": "ENE-01",
        "tipo": "Energia",
        "prioridade": 2,
        "combustivel": 80,
        "massa": 12.0,
        "criticidade": "ALTA",
        "horario_orbita": 10,
        "sensor_ok": True,
        "area_livre": True,
        "atm_ok": True,
    },
    {
        "nome": "MED-01",
        "tipo": "Suporte Médico",
        "prioridade": 2,
        "combustivel": 55,
        "massa": 9.0,
        "criticidade": "ALTA",
        "horario_orbita": 12,
        "sensor_ok": True,
        "area_livre": False,
        "atm_ok": True,
    },
    {
        "nome": "LAB-01",
        "tipo": "Laboratório Científico",
        "prioridade": 3,
        "combustivel": 40,
        "massa": 14.2,
        "criticidade": "MÉDIA",
        "horario_orbita": 14,
        "sensor_ok": False,
        "area_livre": True,
        "atm_ok": True,
    },
    {
        "nome": "LOG-01",
        "tipo": "Logística",
        "prioridade": 4,
        "combustivel": 72,
        "massa": 22.0,
        "criticidade": "MÉDIA",
        "horario_orbita": 16,
        "sensor_ok": True,
        "area_livre": True,
        "atm_ok": False,
    },
    {
        "nome": "SUP-01",
        "tipo": "Suprimentos",
        "prioridade": 5,
        "combustivel": 15,
        "massa": 8.5,
        "criticidade": "BAIXA",
        "horario_orbita": 18,
        "sensor_ok": True,
        "area_livre": True,
        "atm_ok": True,
    },
]


# -----------------------------------------------------------------------------
# FUNÇÕES DE AVALIAÇÃO DE POUSO
# -----------------------------------------------------------------------------

def classificar_status(modulo):
    if modulo["combustivel"] < 20 and modulo["area_livre"]:
        return "Emergência"
    if not modulo["sensor_ok"]:
        return "Bloqueado"
    if not modulo["atm_ok"]:
        return "Bloqueado"
    if not modulo["area_livre"]:
        return "Bloqueado"
    if modulo["combustivel"] < 20:
        return "Bloqueado"
    if modulo["combustivel"] < 40:
        return "Atenção"
    return "Autorizado"


def identificar_anomalia(modulo):
    anomalias = []

    if not modulo["sensor_ok"]:
        anomalias.append("Falha nos sensores de navegação")

    if not modulo["atm_ok"]:
        anomalias.append("Condições atmosféricas desfavoráveis")

    if not modulo["area_livre"]:
        anomalias.append("Área de pouso indisponível")

    if modulo["combustivel"] < 20:
        anomalias.append("Combustível em nível crítico")
    elif modulo["combustivel"] < 40:
        anomalias.append("Combustível abaixo do recomendado")

    if not anomalias:
        return "Nenhuma"

    return ", ".join(anomalias)


def sugerir_acao(status):
    if status == "Autorizado":
        return "Pouso aprovado. Iniciar sequência de descida."
    if status == "Emergência":
        return "Combustível crítico. Executar pouso de emergência imediatamente."
    if status == "Atenção":
        return "Revisar nível de combustível antes de confirmar o pouso."
    return "Pouso não autorizado até correção das falhas."


def motivo_bloqueio(modulo):
    motivos = []

    if not modulo["sensor_ok"]:
        motivos.append("Sensor inoperante")

    if not modulo["atm_ok"]:
        motivos.append("Atmosfera instável")

    if not modulo["area_livre"]:
        motivos.append("Área ocupada")

    if modulo["combustivel"] < 20:
        motivos.append("Combustível insuficiente para manobra segura")

    if not motivos:
        return "Nenhum fator crítico identificado"

    return ", ".join(motivos)


def calcular_prontidao(modulo):
    score = 100

    if not modulo["sensor_ok"]:
        score -= 30

    if not modulo["atm_ok"]:
        score -= 25

    if not modulo["area_livre"]:
        score -= 20

    if modulo["combustivel"] < 20:
        score -= 35
    elif modulo["combustivel"] < 40:
        score -= 15
    elif modulo["combustivel"] < 60:
        score -= 5

    return max(score, 0)


def parecer_final(score):
    if score >= 85:
        return "Módulo apto para pouso"
    if score >= 60:
        return "Módulo requer verificação antes do pouso"
    return "Módulo não autorizado para pouso"


def calcular_autonomia_descida(combustivel, massa, consumo_base=10, fator_massa=0.5):
    energia_disponivel = combustivel
    consumo_real = consumo_base + (massa * fator_massa)
    autonomia = energia_disponivel / consumo_real

    if autonomia < 1.0:
        return 0.0

    return round(autonomia, 2)


# -----------------------------------------------------------------------------
# FUNÇÕES DE BUSCA (busca linear)
# -----------------------------------------------------------------------------

def buscar_menor_combustivel(lista):
    if not lista:
        return None

    menor = lista[0]
    for modulo in lista[1:]:
        if modulo["combustivel"] < menor["combustivel"]:
            menor = modulo

    return menor


def buscar_maior_prioridade(lista):
    if not lista:
        return None

    maior = lista[0]
    for modulo in lista[1:]:
        if modulo["prioridade"] < maior["prioridade"]:
            maior = modulo

    return maior


def buscar_por_nome(lista, nome):
    for modulo in lista:
        if modulo["nome"] == nome:
            return modulo

    return None


def buscar_por_criticidade(lista, nivel):
    return [m for m in lista if m["criticidade"] == nivel]


# -----------------------------------------------------------------------------
# FUNÇÕES DE ORDENAÇÃO
# -----------------------------------------------------------------------------

def ordenar_por_prioridade(lista):
    # Bubble Sort — ordena do menor para o maior valor de prioridade
    n = len(lista)
    lista_ordenada = lista[:]

    for i in range(n - 1):
        for j in range(n - i - 1):
            if lista_ordenada[j]["prioridade"] > lista_ordenada[j + 1]["prioridade"]:
                lista_ordenada[j], lista_ordenada[j + 1] = lista_ordenada[j + 1], lista_ordenada[j]

    return lista_ordenada


def ordenar_por_combustivel(lista):
    # Selection Sort — ordena do menor para o maior nível de combustível
    n = len(lista)
    lista_ordenada = lista[:]

    for i in range(n):
        idx_min = i
        for j in range(i + 1, n):
            if lista_ordenada[j]["combustivel"] < lista_ordenada[idx_min]["combustivel"]:
                idx_min = j
        lista_ordenada[i], lista_ordenada[idx_min] = lista_ordenada[idx_min], lista_ordenada[i]

    return lista_ordenada


# -----------------------------------------------------------------------------
# FUNÇÕES DE ESTRUTURAS LINEARES (fila e pilha)
# -----------------------------------------------------------------------------

# Fila: lista usada como FIFO (enfileira no final, desenfileira no início)
# Pilha: lista usada como LIFO (empilha e desempilha no final)

fila_pouso = []
pilha_log = []
lista_pousados = []
lista_alertas = []


def enfileirar(modulo):
    fila_pouso.append(modulo)


def desenfileirar():
    if fila_pouso:
        return fila_pouso.pop(0)
    return None


def registrar_log(mensagem):
    pilha_log.append(mensagem)


def exibir_ultimo_log():
    if pilha_log:
        return pilha_log.pop()
    return "Nenhuma operação registrada"


# -----------------------------------------------------------------------------
# MODELAGEM MATEMÁTICA — altura durante a descida (função quadrática)
# h(t) = h0 - (1/2) * a * t²
# h0 = altitude inicial (m), a = gravidade marciana (3,72 m/s²)
# -----------------------------------------------------------------------------

def altura_em_descida(t, h0=10000, a=3.72):
    h = h0 - 0.5 * a * t * t
    return max(h, 0)


def tempo_ate_toque(h0=10000, a=3.72):
    return (2 * h0 / a) ** 0.5


# -----------------------------------------------------------------------------
# SIMULAÇÃO PRINCIPAL
# -----------------------------------------------------------------------------

def exibir_linha():
    print("-" * 65)


def exibir_cabecalho():
    print("=" * 65)
    print("   MGPEB — MISSÃO AURORA SIGER")
    print("   Módulo de Gerenciamento de Pouso e Estabilização de Base")
    print("=" * 65)


def exibir_modulo(modulo, status, score):
    print(f"  {modulo['nome']:8} | {modulo['tipo']:24} | {status:12} | Score: {score}")


def simular_mgpeb():
    exibir_cabecalho()

    # Popula a fila com todos os módulos
    for modulo in modulos:
        enfileirar(modulo)
        registrar_log(f"{modulo['nome']} adicionado à fila de pouso.")

    # Exibe fila inicial
    print()
    print("FILA INICIAL DE MÓDULOS (ordem de chegada):")
    exibir_linha()
    for modulo in fila_pouso:
        print(f"  {modulo['nome']:8} | {modulo['tipo']:24} | Prioridade: {modulo['prioridade']} | Combustível: {modulo['combustivel']}%")

    # Reordena por prioridade
    print()
    print("FILA REORDENADA POR PRIORIDADE (Bubble Sort):")
    exibir_linha()
    fila_ordenada = ordenar_por_prioridade(fila_pouso[:])
    fila_pouso.clear()
    for modulo in fila_ordenada:
        fila_pouso.append(modulo)
    for modulo in fila_pouso:
        print(f"  {modulo['nome']:8} | {modulo['tipo']:24} | Prioridade: {modulo['prioridade']} | Combustível: {modulo['combustivel']}%")

    # Resultados de busca
    print()
    print("RESULTADOS DE BUSCA:")
    exibir_linha()

    m = buscar_menor_combustivel(fila_pouso)
    print(f"  Menor combustível    : {m['nome']} ({m['combustivel']}%)")

    m = buscar_maior_prioridade(fila_pouso)
    print(f"  Maior prioridade     : {m['nome']} (prioridade {m['prioridade']})")

    m = buscar_por_nome(fila_pouso, "LAB-01")
    if m:
        print(f"  Busca por 'LAB-01'   : encontrado — sensor_ok={m['sensor_ok']}")

    criticos = buscar_por_criticidade(fila_pouso, "ALTA")
    nomes = [c["nome"] for c in criticos]
    print(f"  Criticidade ALTA     : {', '.join(nomes)}")

    # Processamento da fila
    print()
    print("AVALIAÇÃO DE POUSO — PROCESSAMENTO DA FILA:")
    exibir_linha()

    while fila_pouso:
        modulo = desenfileirar()
        status = classificar_status(modulo)
        score = calcular_prontidao(modulo)
        anomalia = identificar_anomalia(modulo)
        acao = sugerir_acao(status)

        exibir_modulo(modulo, status, score)
        print(f"           Anomalia  : {anomalia}")
        print(f"           Ação      : {acao}")
        print()

        if status in ("Autorizado", "Emergência"):
            lista_pousados.append(modulo)
            registrar_log(f"{modulo['nome']} — pouso executado ({status}).")
        else:
            lista_alertas.append(modulo)
            registrar_log(f"{modulo['nome']} — bloqueado. Motivo: {motivo_bloqueio(modulo)}.")

    # Resumo
    print()
    print("RESUMO FINAL:")
    exibir_linha()
    print(f"  Módulos pousados : {len(lista_pousados)}")
    print(f"  Módulos em alerta: {len(lista_alertas)}")

    print()
    print("  Pousados:")
    for m in lista_pousados:
        score = calcular_prontidao(m)
        print(f"    - {m['nome']} ({m['tipo']}) — {parecer_final(score)}")

    print()
    print("  Em alerta:")
    for m in lista_alertas:
        print(f"    - {m['nome']} ({m['tipo']}) — {motivo_bloqueio(m)}")

    # Modelagem matemática
    print()
    print("MODELAGEM MATEMÁTICA — DESCIDA DO HAB-01:")
    exibir_linha()
    t_total = tempo_ate_toque()
    print(f"  Altitude inicial : 10.000 m")
    print(f"  Gravidade Marte  : 3,72 m/s²")
    print(f"  Tempo até toque  : {t_total:.1f} s")
    print()
    print(f"  {'Tempo (s)':>10} | {'Altitude (m)':>14}")
    print(f"  {'-'*27}")
    for i in range(9):
        t = int(t_total * i / 8)
        h = altura_em_descida(t)
        print(f"  {t:>10} | {h:>14.1f}")
    print(f"  {int(t_total):>10} | {'0.0':>14}  ← toque em solo")

    # Pilha de log
    print()
    print("ÚLTIMAS 3 OPERAÇÕES (Pilha — LIFO):")
    exibir_linha()
    for _ in range(3):
        print(f"  {exibir_ultimo_log()}")

    print()
    print("=" * 65)
    print("  Simulação concluída. Base Aurora Siger operacional.")
    print("=" * 65)


# -----------------------------------------------------------------------------
# EXECUÇÃO
# -----------------------------------------------------------------------------

if __name__ == "__main__":
    simular_mgpeb()
