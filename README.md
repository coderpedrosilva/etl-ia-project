# Pipeline ETL com IA Generativa

Projeto desenvolvido como parte do desafio **"Explorando IA Generativa em um Pipeline de ETL com Python"** da trilha [TOTVS — Fundamentos de Engenharia de Dados e Machine Learning](https://web.dio.me/track/totvs-fundamentos-de-engenharia-de-dados-e-machine-learning) na DIO.

---

## Sobre o Projeto

O pipeline lê uma base de usuários fictícios, gera mensagens personalizadas e salva o resultado enriquecido em um novo arquivo CSV — sem dependência de APIs externas.

```
usuarios.csv  →  [EXTRAÇÃO]  →  [TRANSFORMAÇÃO]  →  [CARGA]  →  usuarios_com_mensagens.csv
```

---

## Estrutura

```
etl-ia-project/
├── etl_pipeline.py            # Script principal do pipeline ETL
├── usuarios.csv               # Dados de entrada (usuários fictícios)
├── usuarios_com_mensagens.csv # Saída gerada pelo pipeline
└── README.md
```

---

## Como Executar

### 1. Clone o repositório
```bash
git clone https://github.com/seu-usuario/etl-ia-project.git
cd etl-ia-project
```

### 2. Execute o pipeline
```bash
python -X utf8 etl_pipeline.py
```

> Não é necessário instalar bibliotecas externas — o projeto usa apenas módulos da biblioteca padrão do Python (`csv`, `random`).

> **Windows:** a flag `-X utf8` é necessária para exibir corretamente os caracteres especiais no terminal.

---

## Etapas do ETL

| Etapa | O que faz |
|-------|-----------|
| **Extração** | Lê `usuarios.csv` com `csv.DictReader` |
| **Transformação** | Gera uma mensagem personalizada por usuário com base no tipo de cartão (Platinum, Gold ou Standard) |
| **Carga** | Salva o resultado enriquecido em `usuarios_com_mensagens.csv` |

---

## Exemplo de Saída

```
👤 Ana Lima (Platinum)
   É um prazer tê-lo(a) conosco, Ana Lima! Sua conta CC-1001 está ativa e pronta
   para uso. Aproveite os benefícios exclusivos do seu cartão Platinum, como acesso
   a salas VIP e cashback premium.

👤 Carlos Souza (Gold)
   Seja muito bem-vindo(a), Carlos Souza! Sua conta CC-1002 está ativa e pronta
   para uso. Com o seu cartão Gold, você tem acesso a descontos especiais e
   programa de pontos acelerado.
```

---

## Tecnologias

- Python 3.10+
- Bibliotecas nativas: `csv`, `random`

---

## Nota sobre a API

O desafio original utilizava a API da Anthropic (Claude) para gerar as mensagens na etapa de Transformação. Conforme orientação da DIO, quando a API está indisponível ou sem chave configurada, o foco deve ser o fluxo ETL em si. Esta implementação segue a **Alternativa 2** sugerida: CSV completo como entrada e geração local das mensagens, mantendo todas as etapas do pipeline intactas.

---

## Licença

MIT
