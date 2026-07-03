# Trade Marketing Assistant

Um agente de IA (para [Claude Code](https://claude.com/claude-code)) que atua como assistente de **trade marketing imobiliário** — ações presenciais de captação, eventos com compradores, patrocínios e toda a gestão operacional por trás (fornecedores, materiais, orçamentos, propostas).

Ele é operado **por conversa**: você relata o que aconteceu em linguagem natural e o agente mantém as planilhas e registros por você — sem você precisar editar planilha na mão.

## Filosofia

- **Cérebro enxuto + playbooks sob demanda.** O `CLAUDE.md` é um índice; o agente lê só o playbook da tarefa do momento, sem poluir o contexto.
- **Código versionado, dados fora.** Este repositório contém o *agente* (instruções e estrutura), **não dados**. As planilhas e documentos que você preencher ficam fora do Git (ver `.gitignore`) — então nada sensível (CNPJ de fornecedor, situação de obra, valores) é publicado.

## Estrutura

```
├── CLAUDE.md                 # Brain do agente (índice + regras)
├── scripts/
│   └── setup.py              # Gera as planilhas vazias
└── Wiki/
    ├── acoes.md              # Meta-playbook: gera ordem de serviço, calendário, pós-ação
    ├── materiais.md          # Logística de materiais (inventário + reservas)
    ├── fornecedores.md       # Recomendação e pendências de pagamento
    ├── orcamentos.md         # RFQ, comparativo e análises de preço
    ├── propostas.md          # Propostas e contrapartidas
    ├── patrocinios.md        # Scorecard de patrocínio
    ├── relacionamento.md     # Cadência de relacionamento por empreendimento
    ├── pecas.md              # Gerador de peças (convites, comunicados, roteiros)
    ├── pap.md · brand-day.md · eventos-internos.md   # Playbooks das frentes de ação
    ├── empreendimentos.example.md    # Modelo — copie para empreendimentos.md e preencha
    └── Orçamentos/ · Propostas/ · Ações/ · Peças/    # Bancos de dados de arquivos
```

## Instalação

1. **Clone** este repositório.
2. **Gere as planilhas vazias:** `python scripts/setup.py` (requer Python 3 + `openpyxl`).
3. **Crie sua base de empreendimentos:** copie `Wiki/empreendimentos.example.md` para `Wiki/empreendimentos.md` e preencha com os seus.
4. **Abra o Claude Code** na pasta e comece a conversar.

## Como usar

Depois de instalado, **todo o uso é por conversa** no Claude Code. Você não abre planilha para editar — você conta ao agente o que aconteceu, em linguagem natural, e ele registra por você (sempre confirmando antes de gravar).

O fluxo é sempre o mesmo:
1. Você relata um fato ou faz um pedido.
2. O agente lê o arquivo certo e confirma o que entendeu.
3. Ele grava e te diz o que mudou.

Exemplos reais do dia a dia:

**Materiais**
> "O corretor João, do gerente José, retirou 500 panfletos do Residencial Aurora"
> "Reserva 2 windbanners e 1 tenda pro Brand Day do dia 12/07"
> "Tenho tenda livre pro dia 20?"

**Fornecedores e orçamentos**
> "Preciso de 500 panfletos na Cidade X, quem chamo?"
> "Salvei o orçamento da gráfica na pasta" — o agente lê o PDF e registra na planilha
> "Como evoluiu o preço do panfleto da Gráfica X ao longo do tempo?"

**Ações**
> "Gera a ordem de serviço do Brand Day de sábado no Supermercado Central"
> "O Brand Day do dia 12 rendeu 18 leads e custou R$ 950"
> "Qual tipo de ação teve o melhor custo por lead esse ano?"

**Patrocínios e relacionamento**
> "Chegou uma proposta de patrocínio da corrida da cidade, avalia pra mim"
> "Quais empreendimentos estão vencidos de relacionamento?"
> "Faz o convite de visita à obra do Residencial Aurora pro dia 20"

A primeira carga de dados (inventário inicial, lista de fornecedores) pode ser feita de uma vez; a partir daí, **tudo é atualização por conversa** — sem ninguém editar planilha na mão.

## Personalização

- Em `CLAUDE.md`, troque `[Empresa]` pelo nome da sua incorporadora e ajuste o contexto.
- Renomeie o **"Brand Day"** para o nome da sua ação em ponto parceiro, se tiver um.
- Ajuste os playbooks conforme as suas frentes de trade.

## Frentes cobertas

| Bloco | O que o agente faz |
|---|---|
| **Execução de ações** | Gera ordem de serviço, mantém o calendário e o relatório pós-ação (custo por lead) |
| **Logística de materiais** | Inventário (consumível × retornável) e reservas com checagem de conflito por data |
| **Fornecedores e orçamentos** | Recomenda fornecedor, gera pedido de orçamento, compara e analisa preços |
| **Patrocínios e relacionamento** | Scorecard de patrocínio, cadência de relacionamento e geração de peças |

## Requisitos

- [Claude Code](https://claude.com/claude-code)
- Python 3 com `openpyxl` (só para gerar as planilhas): `pip install openpyxl`

## Licença

MIT — use, adapte e compartilhe.
