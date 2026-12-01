"""Gera os arquivos de prática do Rota da Aprovação (Excel, Word e PowerPoint)."""
import os
import random
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, PieChart, Reference
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule
from docx import Document
from docx.shared import Pt, RGBColor
from pptx import Presentation
from pptx.util import Inches, Pt as PPt
from pptx.dml.color import RGBColor as PRGB

OUT = os.path.join(os.path.dirname(__file__), '..', 'exercicios')
os.makedirs(OUT, exist_ok=True)

NAVY = '0D1847'
YELLOW = 'FFE14D'
SOFT = 'EDF1FF'
H = Font(bold=True, color='FFFFFF')
HF = PatternFill('solid', fgColor=NAVY)
YF = PatternFill('solid', fgColor=YELLOW)
SF = PatternFill('solid', fgColor=SOFT)
THIN = Side(style='thin', color='C9CFE3')
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
BRL = '"R$" #,##0.00'


def instrucoes(wb, titulo, passos, dica):
    ws = wb.active
    ws.title = 'Instruções'
    ws['A1'] = titulo
    ws['A1'].font = Font(bold=True, size=16, color=NAVY)
    ws['A2'] = 'Rota da Aprovação · exercício grátis · faça na aba "Exercício" e confira na aba "Gabarito"'
    ws['A2'].font = Font(italic=True, color='5A6386')
    ws['A4'] = 'O que fazer'
    ws['A4'].font = Font(bold=True, size=12)
    r = 5
    for i, p in enumerate(passos, 1):
        ws.cell(r, 1, f'{i}. {p}').alignment = Alignment(wrap_text=True, vertical='top')
        ws.row_dimensions[r].height = 32
        r += 1
    r += 1
    ws.cell(r, 1, 'Dica').font = Font(bold=True, size=12)
    ws.cell(r + 1, 1, dica).alignment = Alignment(wrap_text=True, vertical='top')
    ws.row_dimensions[r + 1].height = 46
    ws.column_dimensions['A'].width = 110
    return ws


def cab(ws, row, cols):
    for j, c in enumerate(cols, 1):
        cell = ws.cell(row, j, c)
        cell.font = H
        cell.fill = HF
        cell.alignment = Alignment(horizontal='center', vertical='center')
        cell.border = BOX


def larguras(ws, ws_):
    for col, w in ws_.items():
        ws.column_dimensions[col].width = w


# ---------- 1. Primeiros passos ----------
def ex1():
    wb = Workbook()
    instrucoes(wb, 'Excel 01 · Primeiros passos: lista de compras', [
        'Na aba "Exercício", na coluna D (Total), multiplique a quantidade pelo preço de cada item. Ex.: na D5 digite =B5*C5 e arraste até a D14.',
        'Na célula D16, some todos os totais com a função SOMA.',
        'Na D17, calcule a média de preço dos itens com a função MÉDIA (use a coluna C).',
        'Na D18 e D19, mostre o item mais caro e o mais barato com MÁXIMO e MÍNIMO (coluna C).',
        'Formate as colunas C e D como moeda (R$) e coloque bordas na tabela.',
        'Desafio: na D21, calcule quanto sobra de um orçamento de R$ 300 (célula D20) depois das compras.',
    ], 'Toda fórmula começa com "=". Se aparecer #NOME?, confira se a função foi escrita certo (SOMA, MÉDIA, MÁXIMO, MÍNIMO).')
    itens = [('Arroz 5 kg', 1, 27.9), ('Feijão 1 kg', 2, 8.49), ('Óleo 900 ml', 2, 7.99), ('Café 500 g', 1, 18.5), ('Açúcar 1 kg', 2, 4.79),
             ('Leite 1 L', 6, 5.39), ('Macarrão 500 g', 3, 4.29), ('Ovos (12)', 2, 12.9), ('Frango 1 kg', 2, 14.9), ('Banana 1 kg', 1, 6.99)]
    for nome, gab in (('Exercício', False), ('Gabarito', True)):
        ws = wb.create_sheet(nome)
        ws['A1'] = 'Lista de compras do mês'
        ws['A1'].font = Font(bold=True, size=14, color=NAVY)
        ws['A2'] = 'Valores de exemplo para treino.'
        ws['A2'].font = Font(italic=True, color='5A6386')
        cab(ws, 4, ['Item', 'Quantidade', 'Preço unitário', 'Total'])
        for i, (n, q, p) in enumerate(itens):
            r = 5 + i
            ws.cell(r, 1, n)
            ws.cell(r, 2, q)
            ws.cell(r, 3, p)
            if gab:
                ws.cell(r, 4, f'=B{r}*C{r}')
            for j in range(1, 5):
                ws.cell(r, j).border = BOX
                if j >= 3:
                    ws.cell(r, j).number_format = BRL
        labels = [(16, 'Total da compra', '=SUM(D5:D14)'), (17, 'Preço médio dos itens', '=AVERAGE(C5:C14)'),
                  (18, 'Item mais caro (preço)', '=MAX(C5:C14)'), (19, 'Item mais barato (preço)', '=MIN(C5:C14)'),
                  (20, 'Orçamento do mês', None), (21, 'Sobra do orçamento', '=D20-D16')]
        for r, lab, f in labels:
            ws.cell(r, 3, lab).font = Font(bold=True)
            c = ws.cell(r, 4)
            if r == 20:
                c.value = 300
            elif gab:
                c.value = f
            else:
                c.fill = YF
            c.number_format = BRL
            c.border = BOX
        larguras(ws, {'A': 20, 'B': 13, 'C': 26, 'D': 16})
    wb.save(os.path.join(OUT, 'excel-01-primeiros-passos.xlsx'))


# ---------- 2. Funções essenciais ----------
def ex2():
    wb = Workbook()
    instrucoes(wb, 'Excel 02 · Funções essenciais: boletim da turma', [
        'Na coluna F (Média), calcule a média das 4 notas de cada aluno com MÉDIA. Ex.: =MÉDIA(B5:E5).',
        'Na coluna G (Situação), use SE: se a média for maior ou igual a 7, escreva "Aprovado"; se não, "Recuperação". Ex.: =SE(F5>=7;"Aprovado";"Recuperação").',
        'Na coluna H (Conceito), use PROCV para buscar o conceito na tabela da direita (colunas K e L). Ex.: =PROCV(F5;$K$5:$L$9;2;VERDADEIRO).',
        'Na célula G22, conte quantos alunos foram aprovados com CONT.SE.',
        'Na G23, calcule a média geral da turma.',
        'Na G24, use SOMASE para somar as médias só de quem foi aprovado (desafio).',
        'Pinte de vermelho as médias abaixo de 7 com Formatação Condicional (Página Inicial > Formatação Condicional).',
    ], 'Os $ em $K$5:$L$9 travam a tabela para ela não “andar” quando você arrastar a fórmula. No Excel em português, o separador dos argumentos é ponto e vírgula (;).')
    random.seed(7)
    nomes = ['Ana', 'Bruno', 'Carla', 'Diego', 'Elaine', 'Felipe', 'Gabriela', 'Hugo', 'Isabela', 'João', 'Karina', 'Lucas', 'Marina', 'Nathan', 'Olívia', 'Pedro']
    for nome, gab in (('Exercício', False), ('Gabarito', True)):
        ws = wb.create_sheet(nome)
        ws['A1'] = 'Boletim da turma'
        ws['A1'].font = Font(bold=True, size=14, color=NAVY)
        ws['A2'] = 'Nomes e notas fictícios, para treino.'
        ws['A2'].font = Font(italic=True, color='5A6386')
        cab(ws, 4, ['Aluno', 'Nota 1', 'Nota 2', 'Nota 3', 'Nota 4', 'Média', 'Situação', 'Conceito'])
        rnd = random.Random(7)
        for i, n in enumerate(nomes):
            r = 5 + i
            ws.cell(r, 1, n)
            for j in range(4):
                ws.cell(r, 2 + j, round(rnd.uniform(3.5, 10), 1))
            if gab:
                ws.cell(r, 6, f'=AVERAGE(B{r}:E{r})')
                ws.cell(r, 7, f'=IF(F{r}>=7,"Aprovado","Recuperação")')
                ws.cell(r, 8, f'=VLOOKUP(F{r},$K$5:$L$9,2,TRUE)')
            ws.cell(r, 6).number_format = '0.0'
            for j in range(1, 9):
                ws.cell(r, j).border = BOX
        cab(ws, 4, ['Aluno', 'Nota 1', 'Nota 2', 'Nota 3', 'Nota 4', 'Média', 'Situação', 'Conceito'])
        ws['K3'] = 'Tabela de conceitos'
        ws['K3'].font = Font(bold=True)
        ws['K4'], ws['L4'] = 'Média a partir de', 'Conceito'
        for c in ('K4', 'L4'):
            ws[c].font = H
            ws[c].fill = HF
        for i, (v, c) in enumerate([(0, 'E'), (5, 'D'), (6, 'C'), (7, 'B'), (9, 'A')]):
            ws.cell(5 + i, 11, v).border = BOX
            ws.cell(5 + i, 12, c).border = BOX
        for r, lab, f in [(22, 'Alunos aprovados', '=COUNTIF(G5:G20,"Aprovado")'), (23, 'Média geral da turma', '=AVERAGE(F5:F20)'),
                          (24, 'Soma das médias dos aprovados', '=SUMIF(G5:G20,"Aprovado",F5:F20)')]:
            ws.cell(r, 6, lab).font = Font(bold=True)
            c = ws.cell(r, 7)
            c.border = BOX
            if gab:
                c.value = f
                c.number_format = '0.0'
            else:
                c.fill = YF
        if gab:
            ws.conditional_formatting.add('F5:F20', CellIsRule(operator='lessThan', formula=['7'], font=Font(color='C92A2A', bold=True)))
        larguras(ws, {'A': 14, 'B': 9, 'C': 9, 'D': 9, 'E': 9, 'F': 30, 'G': 14, 'H': 11, 'K': 18, 'L': 11})
    wb.save(os.path.join(OUT, 'excel-02-funcoes-essenciais.xlsx'))


# ---------- 3. Orçamento pessoal ----------
def ex3():
    wb = Workbook()
    instrucoes(wb, 'Excel 03 · Orçamento pessoal do mês', [
        'Na aba "Exercício", a tabela de lançamentos já tem receitas e despesas. Na coluna E (Categoria), use a lista suspensa para escolher a categoria das linhas em amarelo.',
        'No resumo (colunas H e I), use SOMASE para somar o valor de cada categoria. Ex.: =SOMASE($E$5:$E$24;H5;$D$5:$D$24).',
        'Calcule o total de receitas, o total de despesas e o saldo do mês (receitas menos despesas).',
        'Na coluna J, calcule quanto cada categoria representa do total de despesas (%).',
        'Crie um gráfico de pizza com as despesas por categoria (Inserir > Gráfico de Pizza).',
        'Desafio: use SE para mostrar "Sobrou dinheiro" ou "Gastou mais do que ganhou" ao lado do saldo.',
    ], 'Uma planilha de orçamento serve para a vida toda: depois do exercício, troque os valores pelos seus.')
    lanc = [('05/01', 'Salário', 'Receita', 2600, 'Salário'), ('05/01', 'Aluguel', 'Despesa', 750, 'Moradia'), ('06/01', 'Conta de luz', 'Despesa', 142.3, 'Moradia'),
            ('06/01', 'Internet', 'Despesa', 99.9, 'Moradia'), ('07/01', 'Supermercado', 'Despesa', 412.5, 'Alimentação'), ('09/01', 'Ônibus (recarga)', 'Despesa', 120, 'Transporte'),
            ('10/01', 'Farmácia', 'Despesa', 58.4, 'Saúde'), ('12/01', 'Feira', 'Despesa', 86.2, 'Alimentação'), ('14/01', 'Lanche no trabalho', 'Despesa', 64, 'Alimentação'),
            ('15/01', 'Venda de bolo (extra)', 'Receita', 180, 'Renda extra'), ('16/01', 'Curso online (grátis)', 'Despesa', 0, 'Estudos'), ('18/01', 'Gás de cozinha', 'Despesa', 115, 'Moradia'),
            ('19/01', 'Aplicativo de transporte', 'Despesa', 38.7, 'Transporte'), ('20/01', 'Supermercado', 'Despesa', 268.9, 'Alimentação'), ('22/01', 'Cinema', 'Despesa', 46, 'Lazer'),
            ('24/01', 'Conta de água', 'Despesa', 67.8, 'Moradia'), ('25/01', 'Livro para concurso', 'Despesa', 59.9, 'Estudos'), ('27/01', 'Consulta', 'Despesa', 120, 'Saúde'),
            ('28/01', 'Padaria', 'Despesa', 72.6, 'Alimentação'), ('30/01', 'Poupança', 'Despesa', 150, 'Reserva')]
    cats = ['Salário', 'Renda extra', 'Moradia', 'Alimentação', 'Transporte', 'Saúde', 'Estudos', 'Lazer', 'Reserva']
    for nome, gab in (('Exercício', False), ('Gabarito', True)):
        ws = wb.create_sheet(nome)
        ws['A1'] = 'Orçamento pessoal · janeiro'
        ws['A1'].font = Font(bold=True, size=14, color=NAVY)
        ws['A2'] = 'Valores de exemplo, para treino.'
        ws['A2'].font = Font(italic=True, color='5A6386')
        cab(ws, 4, ['Data', 'Descrição', 'Tipo', 'Valor', 'Categoria'])
        dv = DataValidation(type='list', formula1='"' + ','.join(cats) + '"', allow_blank=True)
        ws.add_data_validation(dv)
        for i, (d, desc, t, v, c) in enumerate(lanc):
            r = 5 + i
            for j, val in enumerate([d, desc, t, v], 1):
                ws.cell(r, j, val).border = BOX
            ws.cell(r, 4).number_format = BRL
            cc = ws.cell(r, 5)
            cc.border = BOX
            dv.add(cc)
            if gab or i % 3 != 0:
                cc.value = c
            else:
                cc.fill = YF
        cab(ws, 4, ['Data', 'Descrição', 'Tipo', 'Valor', 'Categoria'])
        for j, t in enumerate(['Categoria', 'Total', '% das despesas'], 8):
            c = ws.cell(4, j, t)
            c.font = H
            c.fill = HF
        for i, c in enumerate(cats):
            r = 5 + i
            ws.cell(r, 8, c).border = BOX
            t = ws.cell(r, 9)
            p = ws.cell(r, 10)
            t.number_format = BRL
            p.number_format = '0.0%'
            t.border = p.border = BOX
            if gab:
                t.value = f'=SUMIF($E$5:$E$24,H{r},$D$5:$D$24)'
                p.value = '-' if c in ('Salário', 'Renda extra') else f'=I{r}/$I$17'
            else:
                t.fill = YF
                p.fill = YF
        for r, lab, f in [(15, 'Total de receitas', '=SUMIF(C5:C24,"Receita",D5:D24)'), (17, 'Total de despesas', '=SUMIF(C5:C24,"Despesa",D5:D24)'),
                          (19, 'Saldo do mês', '=I15-I17'), (20, 'Situação', '=IF(I19>=0,"Sobrou dinheiro","Gastou mais do que ganhou")')]:
            ws.cell(r, 8, lab).font = Font(bold=True)
            c = ws.cell(r, 9)
            c.border = BOX
            if r != 20:
                c.number_format = BRL
            if gab:
                c.value = f
            else:
                c.fill = YF
        if gab:
            ch = PieChart()
            ch.title = 'Despesas por categoria'
            ch.add_data(Reference(ws, min_col=9, min_row=7, max_row=13), titles_from_data=False)
            ch.set_categories(Reference(ws, min_col=8, min_row=7, max_row=13))
            ch.height, ch.width = 8, 12
            ws.add_chart(ch, 'L4')
        larguras(ws, {'A': 8, 'B': 26, 'C': 10, 'D': 13, 'E': 15, 'H': 18, 'I': 14, 'J': 16})
    wb.save(os.path.join(OUT, 'excel-03-orcamento-pessoal.xlsx'))


# ---------- 4. Tabela dinâmica ----------
def ex4():
    wb = Workbook()
    instrucoes(wb, 'Excel 04 · Tabela dinâmica e gráficos: vendas de uma loja', [
        'Clique em qualquer célula da aba "Base" e transforme os dados em Tabela (Ctrl + Alt + T, ou Página Inicial > Formatar como Tabela).',
        'Crie uma Tabela Dinâmica (Inserir > Tabela Dinâmica) em uma nova planilha.',
        'Arraste "Vendedor" para Linhas e "Valor" para Valores: veja quanto cada um vendeu.',
        'Adicione "Mês" em Colunas e "Região" em Filtros. Teste o filtro de região.',
        'Insira uma Segmentação de Dados para "Produto" (Análise da Tabela Dinâmica > Inserir Segmentação).',
        'Crie um Gráfico Dinâmico de colunas com as vendas por vendedor.',
        'Confira seus números na aba "Gabarito", que faz o mesmo resumo com SOMASES.',
    ], 'A tabela dinâmica não muda os dados: ela só resume. Se você alterar a base, clique com o botão direito na tabela dinâmica e escolha Atualizar.')
    rnd = random.Random(42)
    vend = ['Ana', 'Bruno', 'Carla', 'Diego', 'Elaine']
    reg = ['Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul']
    prod = [('Caderno', 18.9), ('Mochila', 129.9), ('Caneta (cx)', 24.5), ('Calculadora', 59.9), ('Agenda', 34.9)]
    meses = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun']
    ws = wb.create_sheet('Base')
    cab(ws, 1, ['Data', 'Mês', 'Vendedor', 'Região', 'Produto', 'Quantidade', 'Preço', 'Valor'])
    rows = []
    for i in range(240):
        m = rnd.randrange(6)
        d = f'{rnd.randint(1, 28):02d}/{m + 1:02d}/2026'
        v = rnd.choice(vend)
        rg = reg[vend.index(v)] if rnd.random() < .7 else rnd.choice(reg)
        p, pr = rnd.choice(prod)
        q = rnd.randint(1, 12)
        rows.append((d, meses[m], v, rg, p, q, pr))
    for i, row in enumerate(rows):
        r = i + 2
        for j, val in enumerate(row, 1):
            ws.cell(r, j, val)
        ws.cell(r, 7).number_format = BRL
        ws.cell(r, 8, f'=F{r}*G{r}').number_format = BRL
    larguras(ws, {'A': 12, 'B': 7, 'C': 11, 'D': 14, 'E': 14, 'F': 12, 'G': 11, 'H': 13})
    ws.freeze_panes = 'A2'
    g = wb.create_sheet('Gabarito')
    g['A1'] = 'Resumo de vendas por vendedor e mês (feito com SOMASES)'
    g['A1'].font = Font(bold=True, size=13, color=NAVY)
    cab(g, 3, ['Vendedor'] + meses + ['Total'])
    for i, v in enumerate(vend):
        r = 4 + i
        g.cell(r, 1, v).border = BOX
        for j, m in enumerate(meses):
            c = g.cell(r, 2 + j, f'=SUMIFS(Base!$H:$H,Base!$C:$C,$A{r},Base!$B:$B,"{m}")')
            c.number_format = BRL
            c.border = BOX
        t = g.cell(r, 8, f'=SUM(B{r}:G{r})')
        t.number_format = BRL
        t.font = Font(bold=True)
        t.border = BOX
    g.cell(9, 1, 'Total').font = Font(bold=True)
    for j in range(2, 9):
        col = 'ABCDEFGH'[j - 1]
        c = g.cell(9, j, f'=SUM({col}4:{col}8)')
        c.number_format = BRL
        c.font = Font(bold=True)
    ch = BarChart()
    ch.title = 'Vendas por vendedor (semestre)'
    ch.add_data(Reference(g, min_col=8, min_row=3, max_row=8), titles_from_data=True)
    ch.set_categories(Reference(g, min_col=1, min_row=4, max_row=8))
    ch.height, ch.width = 8, 14
    g.add_chart(ch, 'A12')
    larguras(g, {'A': 12, 'B': 13, 'C': 13, 'D': 13, 'E': 13, 'F': 13, 'G': 13, 'H': 15})
    wb.save(os.path.join(OUT, 'excel-04-tabela-dinamica.xlsx'))


# ---------- 5. Word ----------
TEXTO = [
    ('Como organizar a rotina de estudos', 0),
    ('Introdução', 1),
    ('Estudar com constância é mais importante do que estudar muitas horas de uma vez. Quem trabalha e estuda precisa de um plano que caiba na própria rotina, com metas pequenas e revisões frequentes.', None),
    ('Planejamento da semana', 1),
    ('Comece listando os horários livres de cada dia. Depois, distribua as matérias de acordo com o peso de cada uma na prova e com o quanto você já sabe de cada assunto.', None),
    ('Revisões', 1),
    ('Revisar em 1, 7 e 30 dias ajuda a guardar o conteúdo na memória de longo prazo. Use resumos curtos, mapas mentais e cartões de pergunta e resposta.', None),
    ('Questões e simulados', 1),
    ('Resolva questões desde a primeira semana. Elas mostram como a banca cobra o conteúdo e quais assuntos ainda precisam de mais atenção.', None),
    ('Conclusão', 1),
    ('Um plano simples, seguido todos os dias, vale mais do que um plano perfeito que fica no papel.', None),
]


def ex5():
    d = Document()
    st = d.styles['Normal']
    st.font.name = 'Calibri'
    st.font.size = Pt(11)
    d.add_paragraph('EXERCÍCIO WORD 01 · Formatação de documento').runs[0].bold = True
    passos = ['Transforme a primeira linha do texto abaixo em "Título" e as linhas Introdução, Planejamento da semana, Revisões, Questões e simulados e Conclusão em "Título 1" (Página Inicial > Estilos).',
              'Deixe os parágrafos de texto justificados, com espaçamento 1,5 entre linhas e recuo de 1,25 cm na primeira linha (Página Inicial > Parágrafo).',
              'Insira um sumário automático depois do título (Referências > Sumário).',
              'Coloque numeração de página no rodapé (Inserir > Número de Página).',
              'No fim do texto, insira uma tabela com 3 colunas: Dia, Matéria e Tempo, com 5 linhas.',
              'Salve o documento também em PDF (Arquivo > Salvar como > PDF).']
    for p in passos:
        d.add_paragraph(p, style='List Number')
    d.add_paragraph('— Texto para formatar (comece daqui para baixo) —').runs[0].italic = True
    for t, _ in TEXTO:
        d.add_paragraph(t)
    d.save(os.path.join(OUT, 'word-01-formatacao.docx'))
    g = Document()
    g.styles['Normal'].font.name = 'Calibri'
    for t, lvl in TEXTO:
        if lvl == 0:
            g.add_heading(t, 0)
        elif lvl == 1:
            g.add_heading(t, 1)
        else:
            p = g.add_paragraph(t)
            p.paragraph_format.first_line_indent = Pt(35)
            p.paragraph_format.line_spacing = 1.5
            p.alignment = 3
    g.add_paragraph('Tabela de exemplo:')
    tb = g.add_table(rows=6, cols=3)
    tb.style = 'Light Grid Accent 1'
    for i, row in enumerate([('Dia', 'Matéria', 'Tempo'), ('Segunda', 'Português', '1h'), ('Terça', 'Raciocínio Lógico', '1h'), ('Quarta', 'Informática', '1h'),
                             ('Quinta', 'Direito Constitucional', '1h'), ('Sexta', 'Revisão', '30 min')]):
        for j, v in enumerate(row):
            tb.cell(i, j).text = v
    g.add_paragraph('Neste gabarito, o sumário e a numeração de página você insere pelo próprio Word, como no exercício.').runs[0].italic = True
    g.save(os.path.join(OUT, 'word-01-gabarito.docx'))


# ---------- 6. PowerPoint ----------
def ex6():
    pr = Presentation()
    pr.slide_width, pr.slide_height = Inches(13.333), Inches(7.5)
    def slide(t, linhas):
        s = pr.slides.add_slide(pr.slide_layouts[1])
        s.shapes.title.text = t
        body = s.placeholders[1].text_frame
        body.clear()
        for i, l in enumerate(linhas):
            p = body.paragraphs[0] if i == 0 else body.add_paragraph()
            p.text = l
            p.font.size = PPt(20)
        return s
    s0 = pr.slides.add_slide(pr.slide_layouts[0])
    s0.shapes.title.text = 'Exercício PowerPoint 01'
    s0.placeholders[1].text = 'Transforme estes slides simples numa apresentação de verdade'
    slide('O que fazer', ['1. Aplique um tema (Design > Temas) e escolha uma variação de cores.',
                          '2. Use o Designer para sugerir layouts (Design > Designer), se aparecer na sua versão.',
                          '3. Nos slides 3 e 4, troque os tópicos por ícones ou imagens (Inserir > Ícones).',
                          '4. Coloque a transição "Esmaecer" em todos os slides (Transições).',
                          '5. Anime os tópicos do slide 4 para aparecerem um por vez (Animações > Surgir).',
                          '6. Escreva anotações do apresentador no slide 5 e ensaie no Modo de Apresentação.'])
    slide('Por que estudar com um plano', ['Você sabe o que estudar a cada dia', 'Matérias de maior peso ganham mais tempo', 'Revisões no momento certo'])
    slide('Como montar o seu plano', ['Escolha o concurso ou o curso', 'Diga quanto tempo tem em cada dia', 'Marque o que foi estudado', 'Ajuste a cada duas semanas'])
    slide('Conclusão', ['Constância vence volume', 'Comece hoje, com 25 minutos'])
    pr.save(os.path.join(OUT, 'powerpoint-01-apresentacao.pptx'))


if __name__ == '__main__':
    ex1(); ex2(); ex3(); ex4(); ex5(); ex6()
    print('\n'.join(sorted(os.listdir(OUT))))
