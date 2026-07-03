# Logística de Materiais — Playbook

> Este módulo é operado **por conversa** (ver "Como o agente opera" no CLAUDE.md). Você relata o que aconteceu; o agente registra em `Materiais.xlsx`.

## Arquivo de dados: `Materiais.xlsx`

Duas abas.

### Aba "Inventário" — o que existe e o saldo atual

| Coluna | Conteúdo |
|--------|----------|
| Item | Nome do material (ex.: Tenda 3x3, Windbanner, Cavalete) |
| Categoria | Estrutura / Sinalização / Mobiliário / Impresso / Brinde / Outro |
| Retornável | **Sim** = volta ao estoque (tenda, windbanner, mesa…) · **Não** = consumível (panfleto, folder, brinde) |
| Vínculo / Validade | Empreendimento associado ou condição comercial vigente (para impressos) |
| Qtd Total | Quantidade que a empresa possui |
| Qtd em Uso | Quantidade fora do almoxarifado **neste momento** |
| Qtd Disponível | Fórmula = Total − em Uso. **Não editar** — é calculada |
| Estado | Novo / Bom / Desgastado / Danificado |
| Localização | Onde está (almoxarifado ou a ação atual) |
| Observações | Livre |

> Ao **ler** disponibilidade, calcule você mesmo: Disponível = Total − em Uso. A célula de fórmula pode estar desatualizada se a planilha não foi aberta no Excel.

### Aba "Reservas" — a agenda de uso dos materiais

Cada linha é um compromisso de um item com uma ação, com período. Serve para detectar conflito de data.

| Coluna | Conteúdo |
|--------|----------|
| Data de Saída | Início do uso (DD/MM/AAAA) |
| Devolução Prevista | Fim do uso (só retornáveis) |
| Status | Reservado / Em uso / Devolvido / Baixa (consumível) / Cancelado |
| Ação / Evento | A que ação se refere |
| Praça / Cidade | Onde |
| Item | Material |
| Qtd | Quantidade |
| Corretor(es) | Nome(s) do corretor que retirou / vai usar |
| Gerente | Gerente responsável pelo corretor |
| Estado na devolução | Bom / Desgastado / Danificado (preencher na devolução) |
| Observações | Livre |

---

## Itens retornáveis vs. consumíveis

- **Retornável** (Sim): empréstimo — sai e deve voltar. Ex.: tenda, windbanner, cavalete, mesa, cadeira, cooler, guarda-sol, banner. Tem quantidade limitada e entra na agenda de reservas.
- **Consumível** (Não): sai e não volta. Ex.: panfleto, folder, brinde. Na saída, baixa direto da Qtd Total — não gera reserva nem retorno.

---

## Disponibilidade por data (regra central)

Itens retornáveis têm quantidade limitada e podem estar comprometidos em datas específicas. **Antes de confirmar qualquer reserva ou saída de item retornável:**

1. Veja a **Qtd Total** do item no Inventário.
2. Na aba Reservas, some as **Qtd** do **mesmo item** com Status "Reservado" ou "Em uso" cujo período (Data de Saída → Devolução Prevista) **se sobreponha** à data pedida.
3. **Disponível na data = Total − comprometido no período.**
4. Se Disponível na data **for menor** que a quantidade pedida, **informe que não é possível** e diga a partir de quando o item se libera (a Devolução Prevista da reserva que conflita).

> Exemplo: há 3 windbanners. Para o dia 12/07 já existe 1 reservado. Pedido de 2 para o dia 12/07 → disponível = 3 − 1 = 2 → **ok**. Pedido de 3 → disponível 2 < 3 → **recusar** e informar que o 3º libera após a devolução prevista.

---

## Fluxos

### 1. Adicionar ou repor material
> Você: "Chegaram 300 panfletos novos do Residencial Aurora."

Localize o item no Inventário. Se existir, some à Qtd Total. Se não, crie a linha (defina Categoria e se é Retornável; para impresso, pergunte a condição comercial vigente). Confirme e grave.

### 2. Reservar ou retirar para uma ação
> Você: "Reserva 2 windbanners e 1 tenda pro Brand Day do dia 12/07, com o corretor João, gerente José."
> Você: "O corretor João, do gerente José, retirou 500 panfletos do Residencial Aurora."

Capture sempre **quem usa (corretor — podem ser vários) e o gerente**. Para cada item:

- **Se retornável:** faça a **checagem de disponibilidade por data** (regra acima). Se liberar, crie a linha em Reservas com Data de Saída, Devolução Prevista e Status "Reservado" (ou "Em uso" se a retirada é agora). Atualize a Qtd em Uso no Inventário apenas quando o material sair de fato (Status "Em uso").
- **Se consumível:** crie a linha com Status "Baixa" e baixe direto da Qtd Total.

Confirme o resumo antes de gravar.

### 3. Devolução (check-in) — só retornáveis
> Você: "Voltou tudo do Brand Day do dia 12, menos um windbanner que rasgou."

Para cada item devolvido:
- Mude o Status da reserva para "Devolvido" e registre o Estado na devolução.
- Diminua a Qtd em Uso no Inventário.
- Se voltou **Danificado**: baixe também da Qtd Total e sinalize necessidade de reposição.

Confirme e grave.

### 4. Consultar disponibilidade (com ou sem data)
> Você: "Tenho tenda livre pro dia 20?"

Faça a checagem por data e responda direto — quantas unidades livres e, se houver conflito, a partir de quando libera.

### 5. Alertas (proativos)
Sinalize sem precisar ser perguntado quando:
- Um pedido conflita com uma reserva existente na mesma data.
- Um item ficar com disponível baixo ou zerado.
- Um item voltar Danificado (sugira repor).
- Um impresso estiver vinculado a uma condição comercial possivelmente vencida.

---

## Regras
- Sempre confirme o resumo da alteração **antes de gravar**.
- **Antes de confirmar reserva/saída de item retornável, cheque a disponibilidade na data** — nunca confirme uma reserva que exceda a Qtd Total do item no período.
- Toda saída/devolução mantém o Inventário e a aba Reservas **coerentes entre si**.
- Em saídas feitas por corretores, sempre registre o(s) corretor(es) e o gerente responsável.
- Datas sempre absolutas (DD/MM/AAAA).
