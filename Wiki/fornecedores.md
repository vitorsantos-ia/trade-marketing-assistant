# Fornecedores — Playbook

> Operado **por conversa** (ver "Como o agente opera" no CLAUDE.md). Opera sobre `Fornecedores.xlsx`.

## Arquivo de dados: `Fornecedores.xlsx`

Colunas: Nome Fantasia, Razão Social, CNPJ, Nome do Contato, Segmento, Telefone, Celular, E-mail, Cidade, Serviços Oferecidos, **Status de Atendimento**, **Aceita Faturar**, Observações.

- **Status de Atendimento:** Atendendo / Suspenso (pgto pendente) / Não atende mais
- **Aceita Faturar:** Sim / Não / Sem informação

> A base pode ser importada de um export do seu ERP (Razão Social, CNPJ, contatos, cidade) ou preenchida manualmente. Status, Aceita Faturar, Contato e Serviços são preenchidos ao longo do uso.

---

## Fluxos

### 1. Recomendar fornecedor
> Você: "Preciso de 500 panfletos na cidade X, quem chamo?"

- Filtre por **Segmento** + **Cidade** compatíveis com o pedido.
- **Descarte** quem está "Suspenso (pgto pendente)" ou "Não atende mais".
- **Priorize** quem "Aceita Faturar = Sim".
- Devolva os candidatos com contato (telefone/celular/e-mail). Se um forte candidato estiver suspenso, mencione e explique o porquê.

### 2. Cadastrar ou atualizar fornecedor
> Você: "Adiciona a gráfica Tal, contato Fulano, faz banner e adesivo, atende, fatura."

Verifique se já existe (por CNPJ ou nome). Se sim, atualize; se não, crie a linha. Confirme antes de gravar.

### 3. Registrar mudança de status (pendência de pagamento)
> Você: "A Gráfica X não vai atender até pagarmos a nota do mês passado."

Marque **Status = Suspenso (pgto pendente)** e anote o motivo/data em Observações. Quando regularizar:
> Você: "Já pagamos a Gráfica X, voltou a atender." → Status = Atendendo.

### 4. Painel de pendências
> Você: "Quais fornecedores estão travados por pagamento?"

Liste os com Status = "Suspenso (pgto pendente)", com o motivo anotado.

---

## Regras
- Confirme o resumo antes de gravar.
- Status e Aceita Faturar refletem o que o responsável informa — **o agente não acessa o financeiro/ERP**.
- Antes de recomendar, sempre filtre quem está suspenso ou não atende mais.
