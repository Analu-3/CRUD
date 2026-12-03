# ============================================================
# SISTEMA DE ADOÇÃO DE GATOS RESGATADOS - ETAPA 2 (REFATORADO)
# Estruturas dinâmicas utilizadas:
#   - LISTA de DICIONÁRIOS : cada gato é um dicionário; a lista cresce
#                            e diminui dinamicamente (sem limite de 5).
#   - DICIONÁRIO           : mapa de ações do menu -> função.
#   - MATRIZ (lista de listas): campos do cadastro [chave, rótulo, tipo].
# ============================================================

gatos = []          # lista dinâmica de dicionários
proximo_id = 1      # identificador único de cada gato

# Matriz: cada linha = [chave, rótulo, tipo de validação]
CAMPOS = [
    ["nome",  "Nome",         "texto"],
    ["idade", "Idade (anos)", "numero"],
    ["sexo",  "Sexo (M/F)",   "sexo"],
    ["cor",   "Cor",          "texto"],
    ["local", "Local onde foi encontrado", "texto"],
]


# ---------------------- FUNÇÕES AUXILIARES ----------------------
def ler_valor(rotulo, tipo, atual=None):
    """Lê e valida um valor. Se 'atual' existir, Enter mantém o valor."""
    while True:
        texto = input(f"{rotulo}" + (f" [{atual}]" if atual else "") + ": ").strip()

        if texto == "" and atual is not None:
            return atual
        if texto == "":
            print("Erro: o campo não pode ficar vazio.")
            continue

        if tipo == "numero":
            if not texto.isdigit():
                print("Erro: digite apenas números.")
                continue
        elif tipo == "sexo":
            texto = texto.upper()
            if texto not in ["M", "F"]:
                print("Erro: digite M ou F.")
                continue
        return texto


def buscar_gato():
    """Pede um ID e devolve o dicionário do gato (ou None)."""
    texto = input("Digite o ID do gato: ").strip()
    if texto.isdigit():
        for gato in gatos:
            if gato["id"] == int(texto):
                return gato
    print("Erro: não existe gato com esse ID.")
    return None


def situacao(gato):
    if gato["adotante"] == "":
        return "DISPONÍVEL para adoção"
    return "JÁ ADOTADO por " + gato["adotante"]


def pedir_adotante():
    while True:
        nome = input("Nome do adotante: ").strip()
        if nome != "":
            return nome
        print("Erro: informe o nome do adotante.")


# --------------------------- CRUD -------------------------------
def cadastrar():
    global proximo_id
    gato = {"id": proximo_id, "adotante": ""}
    print(f"--- Novo cadastro (ID {proximo_id}) ---")
    for chave, rotulo, tipo in CAMPOS:
        gato[chave] = ler_valor(rotulo, tipo)
    gatos.append(gato)
    proximo_id += 1
    print("Gato cadastrado com sucesso! ID:", gato["id"])


def listar():
    if len(gatos) == 0:
        print("Nenhum gato cadastrado.")
        return
    for gato in gatos:
        print()
        print("Cadastro ID", gato["id"])
        for chave, rotulo, tipo in CAMPOS:
            print(f"  {rotulo}: {gato[chave]}")
        print("  Situação:", situacao(gato))


def atualizar():
    gato = buscar_gato()
    if gato is None:
        return
    print("Deixe em branco (Enter) para manter o valor atual.")
    for chave, rotulo, tipo in CAMPOS:
        gato[chave] = ler_valor(rotulo, tipo, gato[chave])

    while True:
        opc = input("Situação 1-Disponível, 2-Adotado (Enter mantém): ").strip()
        if opc == "":
            break
        if opc == "1":
            gato["adotante"] = ""
            break
        if opc == "2":
            if gato["adotante"] == "":
                gato["adotante"] = pedir_adotante()
            break
        print("Erro: digite 1 ou 2.")
    print("Cadastro atualizado com sucesso!")


def excluir():
    gato = buscar_gato()
    if gato is None:
        return
    confirma = input(f"Excluir o gato {gato['nome']}? (S/N): ").strip().upper()
    if confirma == "S":
        gatos.remove(gato)
        print("Cadastro excluído com sucesso!")
    else:
        print("Exclusão cancelada.")


def adotar():
    gato = buscar_gato()
    if gato is None:
        return
    if gato["adotante"] != "":
        print(f"Erro: {gato['nome']} já foi adotado por {gato['adotante']}.")
        return
    gato["adotante"] = pedir_adotante()
    print(f"Adoção registrada! {gato['nome']} agora tem um lar.")


# ------------------------ PROGRAMA PRINCIPAL --------------------
# Dicionário (mapa): opção do menu -> [descrição, função]
MENU = {
    "1": ["Cadastrar gato", cadastrar],
    "2": ["Listar gatos cadastrados", listar],
    "3": ["Atualizar cadastro", atualizar],
    "4": ["Excluir cadastro", excluir],
    "5": ["Registrar adoção", adotar],
    "6": ["Sair do sistema", None],
}

print("=== SISTEMA DE ADOÇÃO DE GATOS ===")

while True:
    print("\n------------- MENU -------------")
    for numero, item in MENU.items():
        print(f"{numero}. {item[0]}")
    opcao = input("Escolha uma opção: ").strip()

    if opcao == "6":
        print("Encerrando o sistema. Obrigado por ajudar os gatinhos!")
        break
    elif opcao in MENU:
        MENU[opcao][1]()
    else:
        print("Erro: opção inválida! Escolha um número de 1 a 6.")
