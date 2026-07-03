# Propostas — Playbook

> Operado **por conversa** (ver "Como o agente opera" no CLAUDE.md). Usa dois recursos juntos:
> - **`Wiki/Propostas/`** — banco de dados de arquivos, em subpastas livres.
> - **`Wiki/Propostas.xlsx`** — registro estruturado para consulta e análise.

## Arquivo de dados: `Propostas.xlsx`

Colunas: Data, Tipo, Natureza, Parte, Descrição, Valor, Contrapartidas, Praça / Cidade, Empreendimento, Prazo / Período, **Status**, Arquivo, Observações.

- **Tipo:** Recebida / Enviada
- **Natureza:** Patrocínio / Parceria / Co-marketing / Fornecimento / Outro
- **Status:** Recebida / Em análise / Aprovada / Recusada / Negociando

---

## Fluxos

### 1. Registrar proposta recebida
> Você: "Salvei a proposta de patrocínio da Corrida da Cidade na pasta" — ou manda o arquivo no chat.

Leia o documento, extraia os dados (natureza, parte, valor, contrapartidas, prazo), registre em `Propostas.xlsx` referenciando o arquivo. Confirme antes de gravar.

### 2. Registrar proposta enviada
> Você: "Enviamos proposta de parceria pra imobiliária tal."

Registre com Tipo = Enviada.

### 3. Avaliar (patrocínio)
Para decidir se vale fechar, use o playbook [patrocinios.md](patrocinios.md): perfil do público × empreendimento ativo na praça × momento reputacional da obra × custo × contrapartidas. Registre a decisão no Status.

### 4. Análises
- "Quais propostas de patrocínio recebemos esse ano?" → filtre Natureza + Data.
- "Quanto investimos em patrocínios no último ano?" → some as Aprovadas no período.
- "O que está em negociação?" → filtre por Status.

---

## Regras
- Confirme o resumo antes de gravar.
- Toda proposta tem **Data** e, sempre que possível, o **Arquivo** referenciado na pasta.
- Valores em reais; datas absolutas (DD/MM/AAAA).
- Vincule a Parte ao cadastro em `Parceiros.xlsx` ou `Fornecedores.xlsx` quando fizer sentido.
