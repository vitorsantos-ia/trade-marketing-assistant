# Cadência de Relacionamento — Playbook

> Operado **por conversa** (ver "Como o agente opera" no CLAUDE.md). Usa `Relacionamento.xlsx` (uma linha por empreendimento) — os toques de relacionamento viram Eventos Internos em `Ações.xlsx`.

Relacionamento com o comprador por empreendimento, com cadência regular — especialmente nos **atrasados**, onde a comunicação proativa é decisiva para evitar crise (ver pontos de atenção em [eventos-internos.md](eventos-internos.md)).

## Arquivo de dados: `Relacionamento.xlsx`

Colunas: Empreendimento, Cidade, Situação da obra, **Cadência sugerida**, Último toque (data), Tipo do último toque, Próximo toque previsto, **Status**, Observações.

- **Cadência sugerida:** Bimestral (atrasados) / Trimestral (em carência ou em entrega) / Semestral (no prazo)
- **Status:** Em dia / Vencido / A iniciar

> Preencha com os seus empreendimentos (um por linha) e defina a cadência conforme a situação de cada obra.

## Fluxos

### 1. Ver quem precisa de relacionamento
> Você: "Quais empreendimentos estão vencidos de relacionamento?"

Liste os com Próximo toque vencido (ou Status = Vencido/A iniciar), **priorizando os atrasados**.

### 2. Registrar um toque
> Você: "Mandamos comunicado de obra do Residencial Aurora hoje."

Atualize Último toque (data + tipo), recalcule o Próximo toque pela cadência, marque Status = Em dia. Se foi visita/evento, registre também como Evento Interno em `Ações.xlsx`.

### 3. Planejar a próxima rodada
Sugira os toques do período, ajude a gerar as peças ([pecas.md](pecas.md)) e a ordem de serviço quando virar evento ([acoes.md](acoes.md)).

## Regras
- Confirme o resumo antes de gravar.
- Priorize os empreendimentos atrasados — comunicação proativa evita crise (boa prática de gestão de crise reputacional).
- Datas absolutas (DD/MM/AAAA).
