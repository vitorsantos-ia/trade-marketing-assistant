# -*- coding: utf-8 -*-
"""
Gera as planilhas vazias do Trade Marketing Assistant, com cabeçalhos,
listas suspensas, formatação condicional e fórmulas.

Uso:  python scripts/setup.py
Requer: openpyxl  (pip install openpyxl)
"""
import os
import sys

try:
    import openpyxl
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.worksheet.datavalidation import DataValidation
    from openpyxl.formatting.rule import FormulaRule
    from openpyxl.utils import get_column_letter
except ImportError:
    print("Falta a biblioteca openpyxl. Instale com:  pip install openpyxl")
    sys.exit(1)

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

WIKI = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "Wiki")
os.makedirs(WIKI, exist_ok=True)

HEADER_FILL = PatternFill("solid", fgColor="1F3864")
HEADER_FONT = Font(color="FFFFFF", bold=True, size=11)
ALT_FILL    = PatternFill("solid", fgColor="EDF2F9")
THIN        = Border(*(Side(style="thin", color="BCC8D8"),) * 4)

GREEN = (PatternFill("solid", fgColor="C6EFCE"), Font(color="276221", bold=True))
YELLOW = (PatternFill("solid", fgColor="FFEB9C"), Font(color="9C6500", bold=True))
RED = (PatternFill("solid", fgColor="FFC7CE"), Font(color="9C0006", bold=True))
GREY = (PatternFill("solid", fgColor="D9D9D9"), Font(color="595959"))
BLUE = (PatternFill("solid", fgColor="BDD7EE"), Font(color="1F3864", bold=True))


def make_sheet(ws, cols, n_rows):
    ws.freeze_panes = "A2"
    for ci, (header, width) in enumerate(cols, 1):
        c = ws.cell(row=1, column=ci, value=header)
        c.font = HEADER_FONT
        c.fill = HEADER_FILL
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = THIN
        ws.column_dimensions[get_column_letter(ci)].width = width
    ws.row_dimensions[1].height = 32
    for ri in range(2, n_rows + 2):
        fill = ALT_FILL if ri % 2 == 0 else PatternFill()
        for ci in range(1, len(cols) + 1):
            cell = ws.cell(row=ri, column=ci)
            cell.fill = fill
            cell.border = THIN
            cell.alignment = Alignment(vertical="center", wrap_text=True)


def dropdown(ws, col, options, n_rows):
    dv = DataValidation(type="list", formula1='"' + ",".join(options) + '"',
                        allow_blank=True, showDropDown=False)
    dv.sqref = f"{col}2:{col}{n_rows + 1}"
    ws.add_data_validation(dv)


def cond(ws, col, mapping, n_rows):
    rng = f"{col}2:{col}{n_rows + 1}"
    for value, (fill, font) in mapping.items():
        ws.conditional_formatting.add(rng, FormulaRule(
            formula=[f'${col}2="{value}"'], stopIfTrue=True, fill=fill, font=font))


def save(wb, name):
    path = os.path.join(WIKI, name)
    wb.save(path)
    print("OK", name)


# ── Fornecedores ────────────────────────────────────────────────────────────
def build_fornecedores(n=120):
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Fornecedores"
    cols = [("Nome Fantasia", 30), ("Razão Social", 32), ("CNPJ", 20),
            ("Nome do Contato", 22), ("Segmento", 20), ("Telefone", 16),
            ("Celular", 16), ("E-mail", 30), ("Cidade", 18),
            ("Serviços Oferecidos", 30), ("Status de Atendimento", 24),
            ("Aceita Faturar", 18), ("Observações", 40)]
    make_sheet(ws, cols, n)
    for ri in range(2, n + 2):
        ws.cell(row=ri, column=3).number_format = "@"  # CNPJ como texto
    dropdown(ws, "E", ["Gráfica", "Brindes", "Estrutura/Tendas", "Sinalização/Banner", "Eventos", "Outro"], n)
    dropdown(ws, "K", ["Atendendo", "Suspenso (pgto pendente)", "Não atende mais"], n)
    dropdown(ws, "L", ["Sim", "Não", "Sem informação"], n)
    cond(ws, "K", {"Atendendo": GREEN, "Suspenso (pgto pendente)": YELLOW, "Não atende mais": RED}, n)
    cond(ws, "L", {"Sim": GREEN, "Não": RED, "Sem informação": GREY}, n)
    save(wb, "Fornecedores.xlsx")


# ── Parceiros ───────────────────────────────────────────────────────────────
def build_parceiros(n=120):
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Parceiros"
    cols = [("Nome Fantasia", 26), ("Razão Social", 32), ("CNPJ", 18),
            ("Nome do Contato", 22), ("Tipo", 24), ("Cidade / Bairro", 22),
            ("Telefone", 16), ("E-mail", 28), ("Perfil do Público", 26),
            ("Última Ação (data)", 18), ("Tipo da Última Ação", 22),
            ("Status", 18), ("Observações", 36)]
    make_sheet(ws, cols, n)
    dropdown(ws, "E", ["Imobiliária", "Corretor", "Estabelecimento Comercial", "Co-marketing", "Outro"], n)
    dropdown(ws, "K", ["PAP", "Brand Day", "Patrocínio", "Outro"], n)
    dropdown(ws, "L", ["Ativo", "Em prospecção", "Inativo"], n)
    cond(ws, "L", {"Ativo": GREEN, "Em prospecção": YELLOW, "Inativo": RED}, n)
    save(wb, "Parceiros.xlsx")


# ── Materiais (Inventário + Reservas) ───────────────────────────────────────
def build_materiais(n=200):
    wb = openpyxl.Workbook()
    inv = wb.active; inv.title = "Inventário"
    cols_inv = [("Item", 28), ("Categoria", 18), ("Retornável", 12),
                ("Vínculo / Validade", 26), ("Qtd Total", 12), ("Qtd em Uso", 12),
                ("Qtd Disponível", 14), ("Estado", 16), ("Localização", 22),
                ("Observações", 34)]
    make_sheet(inv, cols_inv, n)
    dropdown(inv, "B", ["Estrutura", "Sinalização", "Mobiliário", "Impresso", "Brinde", "Outro"], n)
    dropdown(inv, "C", ["Sim", "Não"], n)
    dropdown(inv, "H", ["Novo", "Bom", "Desgastado", "Danificado"], n)
    for ri in range(2, n + 2):
        inv.cell(row=ri, column=7, value=f'=IF(N(E{ri})+N(F{ri})=0,"",N(E{ri})-N(F{ri}))')

    res = wb.create_sheet("Reservas")
    cols_res = [("Data de Saída", 14), ("Devolução Prevista", 16), ("Status", 16),
                ("Ação / Evento", 26), ("Praça / Cidade", 16), ("Item", 24),
                ("Qtd", 8), ("Corretor(es)", 20), ("Gerente", 18),
                ("Estado na devolução", 16), ("Observações", 28)]
    make_sheet(res, cols_res, n)
    dropdown(res, "C", ["Reservado", "Em uso", "Devolvido", "Baixa", "Cancelado"], n)
    dropdown(res, "J", ["Bom", "Desgastado", "Danificado"], n)
    save(wb, "Materiais.xlsx")


# ── Orçamentos ──────────────────────────────────────────────────────────────
def build_orcamentos(n=300):
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Orçamentos"
    cols = [("Data", 14), ("Fornecedor", 30), ("Segmento", 18), ("Item / Serviço", 26),
            ("Especificação", 30), ("Qtd", 10), ("Unidade", 12), ("Valor Unitário", 16),
            ("Valor Total", 16), ("Prazo de Entrega", 16), ("Validade", 14),
            ("Condição de Pagamento", 20), ("Status", 16), ("Arquivo", 28), ("Observações", 34)]
    make_sheet(ws, cols, n)
    for ri in range(2, n + 2):
        ws.cell(row=ri, column=1).number_format = "DD/MM/YYYY"
        ws.cell(row=ri, column=8).number_format = '"R$" #,##0.00'
        ws.cell(row=ri, column=9).number_format = '"R$" #,##0.00'
    dropdown(ws, "C", ["Gráfica", "Brindes", "Estrutura/Tendas", "Sinalização/Banner", "Eventos", "Outro"], n)
    dropdown(ws, "M", ["Recebido", "Em análise", "Aprovado", "Reprovado", "Contratado"], n)
    save(wb, "Orçamentos.xlsx")


# ── Propostas (Propostas + Contrapartidas) ──────────────────────────────────
def build_propostas(n=200):
    wb = openpyxl.Workbook()
    ws = wb.active; ws.title = "Propostas"
    cols = [("Data", 14), ("Tipo", 14), ("Natureza", 18), ("Parte", 28),
            ("Descrição", 34), ("Valor", 16), ("Contrapartidas", 30),
            ("Praça / Cidade", 18), ("Empreendimento", 22), ("Prazo / Período", 18),
            ("Status", 16), ("Arquivo", 28), ("Observações", 34)]
    make_sheet(ws, cols, n)
    for ri in range(2, n + 2):
        ws.cell(row=ri, column=1).number_format = "DD/MM/YYYY"
        ws.cell(row=ri, column=6).number_format = '"R$" #,##0.00'
    dropdown(ws, "B", ["Recebida", "Enviada"], n)
    dropdown(ws, "C", ["Patrocínio", "Parceria", "Co-marketing", "Fornecimento", "Outro"], n)
    dropdown(ws, "K", ["Recebida", "Em análise", "Aprovada", "Recusada", "Negociando"], n)

    cp = wb.create_sheet("Contrapartidas")
    cols_cp = [("Patrocínio / Proposta", 28), ("Contrapartida", 30), ("Prazo", 14),
               ("Responsável", 20), ("Status", 14), ("Data de Entrega", 16), ("Observações", 34)]
    make_sheet(cp, cols_cp, n)
    for ri in range(2, n + 2):
        cp.cell(row=ri, column=3).number_format = "DD/MM/YYYY"
        cp.cell(row=ri, column=6).number_format = "DD/MM/YYYY"
    dropdown(cp, "E", ["Pendente", "Entregue", "Cancelada"], n)
    cond(cp, "E", {"Entregue": GREEN, "Pendente": YELLOW, "Cancelada": RED}, n)
    save(wb, "Propostas.xlsx")


# ── Ações ───────────────────────────────────────────────────────────────────
def build_acoes(n=200):
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Ações"
    cols = [("Data Início", 14), ("Data Fim", 14), ("Tipo", 16), ("Empreendimento", 22),
            ("Praça / Cidade", 18), ("Local / Estabelecimento", 26), ("Responsável", 20),
            ("Gerente", 18), ("Status", 16), ("Custo (R$)", 14), ("Leads Gerados", 14),
            ("Custo por Lead", 14), ("Observações / Resultado", 38)]
    make_sheet(ws, cols, n)
    for ri in range(2, n + 2):
        ws.cell(row=ri, column=1).number_format = "DD/MM/YYYY"
        ws.cell(row=ri, column=2).number_format = "DD/MM/YYYY"
        ws.cell(row=ri, column=10).number_format = '"R$" #,##0.00'
        ws.cell(row=ri, column=12).number_format = '"R$" #,##0.00'
        ws.cell(row=ri, column=12, value=f'=IF(N(K{ri})=0,"",J{ri}/K{ri})')
    dropdown(ws, "C", ["PAP", "Brand Day", "Evento Interno", "Patrocínio", "Outro"], n)
    dropdown(ws, "I", ["Planejada", "Confirmada", "Realizada", "Cancelada"], n)
    cond(ws, "I", {"Realizada": GREEN, "Confirmada": BLUE, "Planejada": YELLOW, "Cancelada": RED}, n)
    save(wb, "Ações.xlsx")


# ── Relacionamento (vazio — preencher com seus empreendimentos) ─────────────
def build_relacionamento(n=60):
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Relacionamento"
    cols = [("Empreendimento", 24), ("Cidade", 16), ("Situação da obra", 22),
            ("Cadência sugerida", 16), ("Último toque", 14), ("Tipo do último toque", 20),
            ("Próximo toque previsto", 18), ("Status", 14), ("Observações", 34)]
    make_sheet(ws, cols, n)
    for ri in range(2, n + 2):
        ws.cell(row=ri, column=5).number_format = "DD/MM/YYYY"
        ws.cell(row=ri, column=7).number_format = "DD/MM/YYYY"
    dropdown(ws, "D", ["Bimestral", "Trimestral", "Semestral"], n)
    dropdown(ws, "F", ["Comunicado", "Visita à obra", "Reunião", "Outro"], n)
    dropdown(ws, "H", ["Em dia", "Vencido", "A iniciar"], n)
    cond(ws, "H", {"Em dia": GREEN, "Vencido": RED, "A iniciar": YELLOW}, n)
    save(wb, "Relacionamento.xlsx")


if __name__ == "__main__":
    print("Gerando planilhas em:", WIKI)
    build_fornecedores()
    build_parceiros()
    build_materiais()
    build_orcamentos()
    build_propostas()
    build_acoes()
    build_relacionamento()
    print("\nPronto. Preencha as planilhas por conversa com o agente.")
