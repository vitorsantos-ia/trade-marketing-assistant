# Execução de Ações — Playbook

> Operado **por conversa** (ver "Como o agente opera" no CLAUDE.md). É o **meta-playbook** que orquestra os demais: ao planejar uma ação, integra o playbook do tipo (PAP/Brand Day/evento/patrocínio) + Materiais + Fornecedores + Empreendimentos.
> Usa **`Wiki/Ações.xlsx`** (calendário + resultados) e **`Wiki/Ações/`** (dossiês de cada ação).

## Arquivo de dados: `Ações.xlsx`

Uma linha por ação, com dados de planejamento e de resultado:

Data Início, Data Fim, Tipo, Empreendimento, Praça / Cidade, Local / Estabelecimento, Responsável, Gerente, **Status**, Custo (R$), Leads Gerados, Custo por Lead (fórmula), Observações / Resultado.

- **Tipo:** PAP / Brand Day / Evento Interno / Patrocínio / Outro
- **Status:** Planejada / Confirmada / Realizada / Cancelada

---

## Fluxos

### 1. Gerar ordem de serviço (briefing da ação)
> Você: "Gera a OS do Brand Day do dia 12/07 no Supermercado Central."

Passo a passo:
1. **Leia o playbook do tipo** de ação ([pap.md](pap.md), [brand-day.md](brand-day.md), [eventos-internos.md](eventos-internos.md), [patrocinios.md](patrocinios.md)).
2. **Confirme o essencial:** data(s), praça/cidade, local, empreendimento a divulgar, responsável e gerente.
3. **Cheque o empreendimento** em [empreendimentos.md](empreendimentos.md): confirme qual está ativo na praça e a situação de obra. **Alerte se for sensível** (ex.: patrocínio de grande exposição numa praça com obra atrasada).
4. **Materiais:** monte o kit do playbook, **cheque disponibilidade na data** em [materiais.md](materiais.md) e crie as reservas. Sinalize faltas ou conflitos.
5. **Fornecedores:** se precisar contratar algo (brinde, impressão, estrutura), sugira fornecedores ([fornecedores.md](fornecedores.md)) ou gere um pedido de orçamento ([orcamentos.md](orcamentos.md)).
6. **Gere a Ordem de Serviço:** ação, data, local, empreendimento, checklist de materiais, fornecedores a acionar, equipe, orientações (vestimenta/postura no PAP), ativações.
7. **Registre a ação** em `Ações.xlsx` (Status Planejada ou Confirmada). Salve a OS em `Wiki/Ações/` se desejar.

### 2. Calendário / agenda
> Você: "O que temos na agenda no próximo mês?"

Liste as ações do período. **Alerte conflitos** de data e de material (duas ações disputando a mesma tenda — cruze com a aba Reservas).

### 3. Registrar resultado (pós-ação)
> Você: "O Brand Day do dia 12 rendeu 18 leads e custou R$ 950."

Mude o Status para Realizada, preencha Custo e Leads Gerados (o Custo por Lead é calculado). Registre observações relevantes (o que funcionou, o que não).

### 4. Relatório e análises
> Você: "Qual tipo de ação teve o melhor custo por lead esse ano?"

Cruze os registros Realizados: ranking por custo por lead, por tipo de ação, por praça ou por estabelecimento. Aponte o que mais rende.

---

## Regras
- Confirme o resumo antes de gravar.
- Ao gerar a OS, mantenha **coerência** com Materiais (reservas) e com o empreendimento da praça.
- **Custo e Leads são informados pelo responsável** — o agente não puxa do CRM nem do financeiro. O custo pode ser somado dos orçamentos contratados quando solicitado.
- Datas absolutas (DD/MM/AAAA); valores em reais.
