# ============================================================
# Desafio: Santander Dev Week - DIO
# ============================================================
# Fluxo:
#   EXTRAÇÃO  → Lê usuarios.csv
#   TRANSFORM → Gera mensagem personalizada (mock local, sem API)
#   CARGA     → Salva resultado em usuarios_com_mensagens.csv
# ============================================================

import csv
import random

INPUT_FILE  = "usuarios.csv"
OUTPUT_FILE = "usuarios_com_mensagens.csv"

# ─────────────────────────────────────────────
# E — EXTRAÇÃO
# ─────────────────────────────────────────────
def extrair_usuarios(caminho: str) -> list[dict]:
    """Lê o CSV e retorna uma lista de dicionários."""
    with open(caminho, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

# ─────────────────────────────────────────────
# T — TRANSFORMAÇÃO  (mock local — sem API)
# ─────────────────────────────────────────────
_SAUDACOES = [
    "Seja muito bem-vindo(a)",
    "É um prazer tê-lo(a) conosco",
    "Olá! Que ótimo ter você aqui",
]

_BENEFICIOS = {
    "Platinum": "Aproveite os benefícios exclusivos do seu cartão Platinum, como acesso a salas VIP e cashback premium.",
    "Gold":     "Com o seu cartão Gold, você tem acesso a descontos especiais e programa de pontos acelerado.",
    "Standard": "Seu cartão Standard garante praticidade e segurança em todas as suas transações do dia a dia.",
}

def gerar_mensagem(usuario: dict) -> str:
    """Gera uma mensagem de boas-vindas personalizada sem depender de API externa."""
    saudacao = random.choice(_SAUDACOES)
    beneficio = _BENEFICIOS.get(usuario["cartao"], "Aproveite os benefícios do seu cartão.")
    return (
        f"{saudacao}, {usuario['nome']}! "
        f"Sua conta {usuario['conta']} está ativa e pronta para uso. "
        f"{beneficio}"
    )

def transformar(usuarios: list[dict]) -> list[dict]:
    """Adiciona o campo 'mensagem' a cada usuário."""
    resultado = []
    for u in usuarios:
        print(f"  → Gerando mensagem para {u['nome']}...")
        u["mensagem"] = gerar_mensagem(u)
        resultado.append(u)
    return resultado

# ─────────────────────────────────────────────
# L — CARGA
# ─────────────────────────────────────────────
def carregar(usuarios: list[dict], caminho: str) -> None:
    """Salva os usuários enriquecidos em um novo CSV."""
    campos = ["nome", "conta", "cartao", "mensagem"]
    with open(caminho, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=campos)
        writer.writeheader()
        writer.writerows(usuarios)

# ─────────────────────────────────────────────
# PIPELINE PRINCIPAL
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 50)
    print("  PIPELINE ETL — IA GENERATIVA")
    print("=" * 50)

    print("\n[1/3] EXTRAÇÃO — Lendo usuarios.csv...")
    usuarios = extrair_usuarios(INPUT_FILE)
    print(f"  → {len(usuarios)} usuários carregados.")

    print("\n[2/3] TRANSFORMAÇÃO — Gerando mensagens com IA...")
    usuarios_enriquecidos = transformar(usuarios)

    print(f"\n[3/3] CARGA — Salvando em {OUTPUT_FILE}...")
    carregar(usuarios_enriquecidos, OUTPUT_FILE)
    print(f"  → Arquivo salvo com sucesso!")

    print("\n" + "=" * 50)
    print("  PIPELINE CONCLUÍDO!")
    print("=" * 50)

    print("\nPreview das mensagens geradas:")
    print("-" * 50)
    for u in usuarios_enriquecidos:
        print(f"\n👤 {u['nome']} ({u['cartao']})")
        print(f"   {u['mensagem']}")
