# Orçamentos — Playbook

> Operado **por conversa** (ver "Como o agente opera" no CLAUDE.md). Usa dois recursos juntos:
> - **`Wiki/Orçamentos/`** — banco de dados de arquivos (PDFs/imagens), organizado em subpastas livres.
> - **`Wiki/Orçamentos.xlsx`** — registro estruturado que viabiliza comparativos e análises.

## Arquivo de dados: `Orçamentos.xlsx`

Colunas: Data, Fornecedor, Segmento, Item / Serviço, Especificação, Qtd, Unidade, Valor Unitário, Valor Total, Prazo de Entrega, Validade, Condição de Pagamento, **Status**, Arquivo, Observações.

- **Status:** Recebido / Em análise / Aprovado / Reprovado / Contratado
- **Arquivo:** caminho do orçamento dentro de `Wiki/Orçamentos/`

> **Orçamento ≠ pagamento.** O que foi efetivamente fechado é marcado como **Contratado**. As análises de "quanto pagamos" somam o que está Contratado/Aprovado — não há integração com o financeiro real.

---

## Fluxos

### 1. Gerar pedido de orçamento (RFQ)
> Você: "Pede orçamento de 500 panfletos 4x4, couché 150g, A5, pra essas 3 gráficas."

Gere o texto padronizado do pedido (especificação, quantidade, prazo desejado, contato) pronto para enviar por e-mail/WhatsApp.

### 2. Registrar orçamento recebido
> Você: "Salvei o orçamento da Gráfica X na pasta" — ou manda o arquivo no chat.

- **Leia o documento** (PDF/imagem), extraia os dados-chave (item, especificação, qtd, valor unitário, valor total, prazo, validade, condição de pagamento).
- Registre uma linha em `Orçamentos.xlsx`, referenciando o caminho do Arquivo.
- Se informado por conversa (sem arquivo), registre do mesmo jeito.
- Confirme o resumo antes de gravar.

### 3. Comparativo
> Você: "Compara os 3 orçamentos de panfleto."

Monte uma tabela lado a lado (fornecedor, valor unitário, valor total, prazo, condição) e dê uma recomendação objetiva (melhor preço, melhor prazo, melhor custo-benefício).

### 4. Análises (sobre o banco de dados)
Responda cruzando os registros da planilha:

- **Evolução de preço:** "Como evoluiu o preço do panfleto da Gráfica X?" → filtre Item + Fornecedor, ordene por Data, mostre a série de valores e a variação.
- **Custo-benefício:** "Qual fornecedor tem o melhor custo-benefício para tendas?" → compare os fornecedores para o mesmo item, ponderando valor, prazo e condição.
- **Histórico de gasto:** "Quanto pagamos em comunicação visual no último trimestre?" → some os registros Contratado/Aprovado do período e segmento.

---

## Regras
- Confirme o resumo antes de gravar.
- Todo orçamento tem **Data** e, sempre que possível, o **Arquivo** referenciado na pasta.
- Valores em reais; datas absolutas (DD/MM/AAAA).
- Vincule o Fornecedor ao cadastro em `Fornecedores.xlsx` (mesmo nome).
- Deixe claro nas análises de gasto que o número reflete o que está marcado como Contratado/Aprovado.
