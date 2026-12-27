# Imagens de destaque do Guia trabalhista: uma ilustração por tema, desenhada aqui (sem foto de banco, sem texto copiado).
# Gera guia/img/capa/<slug>.webp (1200x630, página do tema), guia/img/capa/<slug>-p.webp (720x378, cartões)
# e guia/img/<slug>.png (1200x630 com o título, para WhatsApp e Google).
import os, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = 2                      # desenha em 2x e reduz, para bordas lisas
W, H = 1200, 630
FD = '/usr/share/fonts/opentype/inter/'
def fonte(peso, tam): return ImageFont.truetype(FD + 'InterDisplay-%s.otf' % peso, int(tam * S))

# cores por categoria: fundo (2), destaque, segundo destaque
CORES = {
    'Jornada e ponto':         ((12, 45, 120), (5, 22, 66), (59, 151, 255), (52, 211, 153)),
    'Férias':                  ((6, 95, 112), (4, 52, 78), (253, 186, 45), (56, 189, 248)),
    'Salário e benefícios':    ((6, 84, 64), (3, 44, 44), (250, 204, 21), (52, 211, 153)),
    'Contratação':             ((55, 48, 163), (28, 25, 82), (129, 140, 248), (251, 191, 36)),
    'Desligamento':            ((40, 52, 76), (13, 20, 38), (251, 113, 133), (96, 165, 250)),
    'Licenças e estabilidade': ((98, 32, 150), (45, 15, 98), (244, 114, 182), (196, 181, 253)),
    'Saúde e segurança':       ((140, 52, 16), (66, 20, 8), (251, 146, 60), (250, 204, 21)),
    'Regras gerais':           ((12, 80, 120), (6, 40, 66), (56, 189, 248), (250, 204, 21)),
}
BR = (255, 255, 255); TINTA = (15, 23, 42); CINZA = (203, 213, 225); CLARO = (241, 245, 249)

# número ou frase curta que resume cada tema, e a legenda embaixo
FATO = {
    'escala-5x2-jornada-42-horas': ('5x2', '42 horas por semana desde 16/12/2026'),
    'jornada-de-trabalho': ('42h', 'por semana, e 40h a partir de 16/12/2027'),
    'horas-extras': ('+50%', 'no mínimo, com até 2 horas extras por dia'),
    'banco-de-horas': ('6 meses', 'para compensar no acordo individual'),
    'intervalo-para-almoco-intrajornada': ('1 a 2h', 'de intervalo na jornada acima de 6 horas'),
    'intervalo-entre-jornadas-interjornada': ('11h', 'de descanso entre uma jornada e outra'),
    'trabalho-aos-domingos-no-comercio': ('1 em 3', 'domingos de folga no comércio'),
    'descanso-semanal-remunerado-dsr-e-domingos': ('2 dias', 'de repouso semanal remunerado'),
    'feriados': ('Em dobro', 'o feriado trabalhado sem folga'),
    'adicional-noturno': ('20%', 'de adicional das 22h às 5h'),
    'registro-de-ponto': ('+20', 'empregados no local: ponto obrigatório'),
    'tempo-que-nao-conta-como-jornada': ('Art. 4º', 'da CLT: o que não é tempo de trabalho'),
    'ferias-direito-e-duracao': ('30 dias', 'de férias a cada 12 meses'),
    'ferias-quando-conceder-e-fracionar': ('3 partes', 'é o máximo para dividir as férias'),
    'ferias-aviso-e-pagamento': ('30 dias', 'de aviso, e o pagamento 2 dias antes'),
    'ferias-em-dobro': ('Em dobro', 'quando passa do período concessivo'),
    'abono-pecuniario-vender-ferias': ('10 dias', 'de férias que podem ser vendidos'),
    'salario-minimo-2027': ('R$ 1.743', 'é o salário mínimo desde 01/01/2027'),
    'salario-minimo-2026': ('R$ 1.621', 'foi o salário mínimo em 2026'),
    'imposto-de-renda-na-folha-2026': ('R$ 5 mil', 'por mês sem imposto de renda em 2026'),
    '13-salario': ('13º', '2ª parcela até 20 de dezembro'),
    'pagamento-do-salario': ('5º dia útil', 'é o prazo do salário mensal'),
    'descontos-no-salario': ('Art. 462', 'da CLT: o que pode descontar'),
    'equiparacao-salarial': ('Art. 461', 'da CLT: mesma função, mesmo salário'),
    'igualdade-salarial-entre-homens-e-mulheres': ('Lei 14.611', 'igualdade salarial entre homens e mulheres'),
    'consignado-do-trabalhador': ('Consignado', 'desconto na folha e repasse no prazo'),
    'vale-transporte': ('6%', 'é o desconto máximo do salário básico'),
    'gorjetas': ('Gorjeta', 'é dos empregados, com a nota'),
    'rescisao-sem-justa-causa-verbas': ('40%', 'de multa sobre o FGTS'),
    'pedido-de-demissao': ('30 dias', 'de aviso de quem pede para sair'),
    'aviso-previo': ('30 a 90', 'dias de aviso prévio'),
    'prazo-para-pagar-a-rescisao': ('10 dias', 'para pagar a rescisão'),
    'justa-causa': ('Art. 482', 'da CLT: os motivos de justa causa'),
    'rescisao-indireta': ('Art. 483', 'da CLT: falta grave da empresa'),
    'demissao-por-acordo': ('20%', 'de multa do FGTS no acordo'),
    'fgts-deposito-e-multa-de-40': ('8%', 'de depósito até o dia 20'),
    'seguro-desemprego': ('12 meses', 'de trabalho para o 1º pedido'),
    'licenca-paternidade': ('10 dias', 'de licença-paternidade em 2027'),
    'licenca-maternidade': ('120 dias', 'ou 180 na Empresa Cidadã'),
    'estabilidade-da-gestante': ('5 meses', 'de estabilidade após o parto'),
    'estabilidade-por-acidente-de-trabalho': ('12 meses', 'de estabilidade após a volta'),
    'afastamento-por-doenca-15-primeiros-dias': ('15 dias', 'pagos pela empresa'),
    'atestado-medico': ('Atestado', 'quando abona a falta'),
    'cipa-estabilidade': ('1 ano', 'de estabilidade após o mandato'),
    'faltas-justificadas-por-lei': ('Art. 473', 'da CLT: faltas permitidas'),
    'contrato-de-experiencia': ('90 dias', 'no máximo, com uma prorrogação'),
    'trabalho-intermitente': ('3 dias', 'de antecedência para convocar'),
    'teletrabalho-home-office': ('15 dias', 'de transição para o presencial'),
    'jovem-aprendiz': ('5% a 15%', 'de aprendizes no estabelecimento'),
    'estagio': ('6h', 'por dia, e até 2 anos de estágio'),
    'cota-de-pcd': ('2% a 5%', 'das vagas a partir de 100 empregados'),
    'esocial-na-admissao': ('eSocial', 'admissão antes do primeiro dia'),
    'riscos-psicossociais-nr-1': ('NR-1', 'riscos psicossociais desde 26/05/2026'),
    'insalubridade': ('10 a 40%', 'do salário mínimo'),
    'periculosidade': ('30%', 'de adicional sobre o salário'),
    'exames-ocupacionais-aso': ('ASO', 'admissional, periódico e demissional'),
    'lei-do-comerciario': ('Lei 12.790', 'as regras do comerciário'),
    'convencao-coletiva-x-lei': ('CCT x lei', 'o que pode e o que não pode'),
    'prescricao-trabalhista': ('5 e 2 anos', 'são os prazos da ação trabalhista'),
    'lgpd-dados-dos-funcionarios': ('LGPD', 'dados dos funcionários no RH'),
    'advertencia': ('Advertência', 'por escrito e logo após a falta'),
    'suspensao-disciplinar': ('30 dias', 'de suspensão, no máximo'),
    'uniforme': ('Uniforme', 'quem define e quem lava'),
}

# desenho de cada tema (o padrão vem da categoria)
PADRAO = {'Jornada e ponto': 'relogio', 'Férias': 'praia', 'Salário e benefícios': 'moedas', 'Contratação': 'cracha',
          'Desligamento': 'documento', 'Licenças e estabilidade': 'escudo', 'Saúde e segurança': 'capacete', 'Regras gerais': 'balanca'}
MOTIVO = {
    'escala-5x2-jornada-42-horas': 'calendario', 'descanso-semanal-remunerado-dsr-e-domingos': 'calendario',
    'trabalho-aos-domingos-no-comercio': 'loja', 'feriados': 'calendario', 'adicional-noturno': 'lua',
    'intervalo-para-almoco-intrajornada': 'cafe', 'intervalo-entre-jornadas-interjornada': 'lua', 'registro-de-ponto': 'celular',
    'ferias-aviso-e-pagamento': 'calendario', 'abono-pecuniario-vender-ferias': 'moedas', 'ferias-em-dobro': 'praia',
    '13-salario': 'contracheque', 'pagamento-do-salario': 'contracheque', 'descontos-no-salario': 'contracheque',
    'imposto-de-renda-na-folha-2026': 'contracheque', 'consignado-do-trabalhador': 'contracheque',
    'equiparacao-salarial': 'balanca', 'igualdade-salarial-entre-homens-e-mulheres': 'balanca', 'vale-transporte': 'onibus',
    'gorjetas': 'moedas', 'pedido-de-demissao': 'caixa', 'rescisao-sem-justa-causa-verbas': 'caixa', 'demissao-por-acordo': 'caixa',
    'fgts-deposito-e-multa-de-40': 'moedas', 'seguro-desemprego': 'moedas',
    'licenca-paternidade': 'coracao', 'licenca-maternidade': 'coracao', 'estabilidade-da-gestante': 'coracao',
    'afastamento-por-doenca-15-primeiros-dias': 'cruz', 'atestado-medico': 'cruz', 'faltas-justificadas-por-lei': 'calendario',
    'contrato-de-experiencia': 'documento', 'trabalho-intermitente': 'celular', 'teletrabalho-home-office': 'notebook',
    'esocial-na-admissao': 'notebook', 'exames-ocupacionais-aso': 'cruz', 'riscos-psicossociais-nr-1': 'coracao',
    'lgpd-dados-dos-funcionarios': 'cadeado', 'advertencia': 'documento', 'suspensao-disciplinar': 'documento',
    'uniforme': 'camiseta', 'prescricao-trabalhista': 'calendario', 'lei-do-comerciario': 'loja',
}

def p(*v): return [int(x * S) for x in v]

# ---------------------------------------------------------------- desenhos (cx, cy = centro; u = unidade ~ 1/100 do desenho)
def relogio(d, cx, cy, u, A, B):
    d.ellipse(p(cx - 150*u, cy - 150*u, cx + 150*u, cy + 150*u), fill=A)
    d.ellipse(p(cx - 128*u, cy - 128*u, cx + 128*u, cy + 128*u), fill=BR)
    for i in range(12):
        a = i * math.pi / 6; r1 = 112*u if i % 3 else 100*u
        d.line(p(cx + r1*math.cos(a), cy + r1*math.sin(a), cx + 120*u*math.cos(a), cy + 120*u*math.sin(a)), fill=TINTA, width=int((7 if i % 3 == 0 else 4)*u*S))
    d.line(p(cx, cy, cx, cy - 86*u), fill=TINTA, width=int(12*u*S))
    d.line(p(cx, cy, cx + 62*u, cy + 34*u), fill=TINTA, width=int(10*u*S))
    d.line(p(cx, cy + 20*u, cx - 70*u, cy - 82*u), fill=B, width=int(5*u*S))
    d.ellipse(p(cx - 13*u, cy - 13*u, cx + 13*u, cy + 13*u), fill=B)
    d.rounded_rectangle(p(cx - 30*u, cy - 178*u, cx + 30*u, cy - 152*u), radius=int(8*u*S), fill=A)

def calendario(d, cx, cy, u, A, B, slug=''):
    x0, y0, x1, y1 = cx - 165*u, cy - 140*u, cx + 165*u, cy + 150*u
    d.rounded_rectangle(p(x0, y0, x1, y1), radius=int(26*u*S), fill=BR)
    d.rounded_rectangle(p(x0, y0, x1, y0 + 70*u), radius=int(26*u*S), fill=A)
    d.rectangle(p(x0, y0 + 40*u, x1, y0 + 70*u), fill=A)
    for x in (x0 + 80*u, x1 - 80*u):
        d.rounded_rectangle(p(x - 9*u, y0 - 24*u, x + 9*u, y0 + 22*u), radius=int(9*u*S), fill=CINZA)
    cw = (x1 - x0 - 40*u) / 7; ch = 46*u
    for r in range(4):
        for c in range(7):
            xx = x0 + 20*u + c*cw; yy = y0 + 90*u + r*(ch + 8*u)
            cor = B if c >= 5 else (219, 234, 254)
            if slug == 'feriados' and (r, c) == (2, 2): cor = (251, 113, 133)
            if slug == 'prescricao-trabalhista' and r == 3 and c > 3: cor = (251, 113, 133)
            d.rounded_rectangle(p(xx + 3*u, yy, xx + cw - 3*u, yy + ch), radius=int(9*u*S), fill=cor)
    if slug == 'faltas-justificadas-por-lei':
        d.line(p(x0 + 40*u, y1 - 40*u, cx, y1 + 5*u), fill=B, width=int(16*u*S))

def lua(d, cx, cy, u, A, B, fundo):
    d.ellipse(p(cx - 130*u, cy - 130*u, cx + 130*u, cy + 130*u), fill=(253, 230, 138))
    d.ellipse(p(cx - 70*u, cy - 165*u, cx + 175*u, cy + 80*u), fill=fundo)
    for (x, y, r) in ((cx + 120*u, cy + 60*u, 14), (cx + 60*u, cy + 140*u, 10), (cx - 160*u, cy - 120*u, 12), (cx + 160*u, cy - 150*u, 9)):
        r = r*u; d.polygon(p(x, y - 2*r, x + r*.5, y - r*.5, x + 2*r, y, x + r*.5, y + r*.5, x, y + 2*r, x - r*.5, y + r*.5, x - 2*r, y, x - r*.5, y - r*.5), fill=BR)

def cafe(d, cx, cy, u, A, B):
    d.ellipse(p(cx - 170*u, cy + 95*u, cx + 170*u, cy + 150*u), fill=CINZA)
    d.ellipse(p(cx + 60*u, cy - 50*u, cx + 175*u, cy + 65*u), outline=BR, width=int(24*u*S))
    d.rounded_rectangle(p(cx - 125*u, cy - 90*u, cx + 105*u, cy + 125*u), radius=int(46*u*S), fill=BR)
    d.rectangle(p(cx - 125*u, cy - 90*u, cx + 105*u, cy - 40*u), fill=BR)
    d.rounded_rectangle(p(cx - 125*u, cy - 10*u, cx + 105*u, cy + 22*u), radius=int(4*u*S), fill=A)
    for dx in (-60, 0, 60):
        x = cx - 10*u + dx*u
        d.arc(p(x - 20*u, cy - 190*u, x + 20*u, cy - 140*u), 90, 270, fill=BR, width=int(9*u*S))
        d.arc(p(x - 20*u, cy - 145*u, x + 20*u, cy - 100*u), 270, 90, fill=BR, width=int(9*u*S))

def praia(d, cx, cy, u, A, B):
    d.ellipse(p(cx - 140*u, cy - 175*u, cx - 40*u, cy - 75*u), fill=(253, 224, 71))
    d.ellipse(p(cx - 200*u, cy + 90*u, cx + 200*u, cy + 190*u), fill=(253, 230, 138))
    d.line(p(cx + 20*u, cy - 90*u, cx - 20*u, cy + 140*u), fill=BR, width=int(10*u*S))
    d.pieslice(p(cx - 130*u, cy - 170*u, cx + 170*u, cy + 10*u), 180, 360, fill=BR)
    for i, a0 in enumerate(range(180, 360, 36)):
        if i % 2 == 0: d.pieslice(p(cx - 130*u, cy - 170*u, cx + 170*u, cy + 10*u), a0, a0 + 36, fill=A)
    d.rounded_rectangle(p(cx + 40*u, cy + 60*u, cx + 160*u, cy + 120*u), radius=int(12*u*S), fill=B)

def moedas(d, cx, cy, u, A, B):
    d.rounded_rectangle(p(cx - 160*u, cy - 150*u, cx + 120*u, cy - 10*u), radius=int(16*u*S), fill=B)
    d.ellipse(p(cx - 50*u, cy - 110*u, cx + 10*u, cy - 50*u), outline=BR, width=int(8*u*S))
    for (x, n) in ((cx - 110*u, 4), (cx + 10*u, 6), (cx + 130*u, 3)):
        for i in range(n):
            y = cy + 140*u - i*30*u
            d.ellipse(p(x - 62*u, y - 22*u, x + 62*u, y + 22*u), fill=(202, 138, 4))
            d.ellipse(p(x - 62*u, y - 32*u, x + 62*u, y + 12*u), fill=(250, 204, 21))
        y = cy + 140*u - (n - 1)*30*u
        d.ellipse(p(x - 40*u, y - 24*u, x + 40*u, y + 4*u), outline=(202, 138, 4), width=int(5*u*S))

def contracheque(d, cx, cy, u, A, B):
    d.rounded_rectangle(p(cx - 140*u, cy - 175*u, cx + 140*u, cy + 175*u), radius=int(20*u*S), fill=BR)
    d.rounded_rectangle(p(cx - 140*u, cy - 175*u, cx + 140*u, cy - 115*u), radius=int(20*u*S), fill=A)
    d.rectangle(p(cx - 140*u, cy - 140*u, cx + 140*u, cy - 115*u), fill=A)
    for i in range(5):
        y = cy - 85*u + i*38*u
        d.rounded_rectangle(p(cx - 110*u, y, cx + 10*u - (i % 2)*40*u, y + 14*u), radius=int(7*u*S), fill=CINZA)
        d.rounded_rectangle(p(cx + 50*u, y, cx + 110*u, y + 14*u), radius=int(7*u*S), fill=CINZA)
    d.rounded_rectangle(p(cx - 110*u, cy + 110*u, cx + 110*u, cy + 150*u), radius=int(12*u*S), fill=B)
    d.ellipse(p(cx + 70*u, cy + 40*u, cx + 210*u, cy + 180*u), fill=(250, 204, 21))
    d.text(tuple(p(cx + 140*u, cy + 110*u)), 'R$', font=fonte('ExtraBold', 46*u), fill=(133, 77, 14), anchor='mm')

def balanca(d, cx, cy, u, A, B):
    d.rounded_rectangle(p(cx - 90*u, cy + 140*u, cx + 90*u, cy + 165*u), radius=int(12*u*S), fill=BR)
    d.rectangle(p(cx - 8*u, cy - 130*u, cx + 8*u, cy + 145*u), fill=BR)
    d.ellipse(p(cx - 22*u, cy - 160*u, cx + 22*u, cy - 116*u), fill=A)
    d.rounded_rectangle(p(cx - 170*u, cy - 128*u, cx + 170*u, cy - 112*u), radius=int(8*u*S), fill=BR)
    for x in (cx - 150*u, cx + 150*u):
        d.line(p(x, cy - 120*u, x - 60*u, cy + 10*u), fill=CINZA, width=int(5*u*S))
        d.line(p(x, cy - 120*u, x + 60*u, cy + 10*u), fill=CINZA, width=int(5*u*S))
        d.pieslice(p(x - 75*u, cy - 40*u, x + 75*u, cy + 50*u), 0, 180, fill=A)

def onibus(d, cx, cy, u, A, B):
    d.rounded_rectangle(p(cx - 185*u, cy - 120*u, cx + 185*u, cy + 100*u), radius=int(36*u*S), fill=BR)
    d.rounded_rectangle(p(cx - 185*u, cy + 20*u, cx + 185*u, cy + 100*u), radius=int(30*u*S), fill=A)
    for i in range(4):
        x = cx - 160*u + i*82*u
        d.rounded_rectangle(p(x, cy - 95*u, x + 70*u, cy - 15*u), radius=int(12*u*S), fill=(186, 230, 253))
    for x in (cx - 110*u, cx + 110*u):
        d.ellipse(p(x - 42*u, cy + 62*u, x + 42*u, cy + 146*u), fill=TINTA)
        d.ellipse(p(x - 18*u, cy + 86*u, x + 18*u, cy + 122*u), fill=CINZA)
    d.ellipse(p(cx + 150*u, cy + 40*u, cx + 172*u, cy + 62*u), fill=(253, 224, 71))

def documento(d, cx, cy, u, A, B):
    x0, y0, x1, y1 = cx - 130*u, cy - 175*u, cx + 130*u, cy + 175*u
    d.polygon(p(x0, y0, x1 - 60*u, y0, x1, y0 + 60*u, x1, y1, x0, y1), fill=BR)
    d.polygon(p(x1 - 60*u, y0, x1 - 60*u, y0 + 60*u, x1, y0 + 60*u), fill=CINZA)
    d.rounded_rectangle(p(x0 + 30*u, y0 + 40*u, x0 + 150*u, y0 + 62*u), radius=int(10*u*S), fill=A)
    for i in range(5):
        y = y0 + 100*u + i*36*u
        d.rounded_rectangle(p(x0 + 30*u, y, x1 - 30*u - (i % 3)*40*u, y + 13*u), radius=int(6*u*S), fill=CINZA)
    d.line(p(x0 + 40*u, y1 - 60*u, x0 + 70*u, y1 - 85*u, x0 + 100*u, y1 - 55*u, x0 + 135*u, y1 - 80*u), fill=TINTA, width=int(6*u*S), joint='curve')
    # caneta
    d.polygon(p(cx + 105*u, cy + 40*u, cx + 135*u, cy + 70*u, cx + 40*u, cy + 165*u, cx + 10*u, cy + 135*u), fill=B)
    d.polygon(p(cx + 10*u, cy + 135*u, cx + 40*u, cy + 165*u, cx - 5*u, cy + 180*u), fill=TINTA)

def caixa(d, cx, cy, u, A, B):
    d.rounded_rectangle(p(cx - 30*u, cy - 170*u, cx + 70*u, cy - 40*u), radius=int(14*u*S), fill=BR)
    d.ellipse(p(cx - 120*u, cy - 120*u, cx - 20*u, cy - 20*u), fill=B)
    d.polygon(p(cx - 180*u, cy - 60*u, cx + 180*u, cy - 60*u, cx + 160*u, cy + 160*u, cx - 160*u, cy + 160*u), fill=(217, 164, 93))
    d.polygon(p(cx - 180*u, cy - 60*u, cx - 220*u, cy - 10*u, cx - 140*u, cy - 10*u), fill=(196, 140, 72))
    d.polygon(p(cx + 180*u, cy - 60*u, cx + 220*u, cy - 10*u, cx + 140*u, cy - 10*u), fill=(196, 140, 72))
    d.rounded_rectangle(p(cx - 70*u, cy + 20*u, cx + 70*u, cy + 70*u), radius=int(8*u*S), fill=(253, 230, 196))

def escudo(d, cx, cy, u, A, B, coracao=False):
    pts = p(cx, cy - 175*u, cx + 150*u, cy - 120*u, cx + 140*u, cy + 30*u, cx, cy + 175*u, cx - 140*u, cy + 30*u, cx - 150*u, cy - 120*u)
    d.polygon(pts, fill=BR)
    pts2 = p(cx, cy - 145*u, cx + 120*u, cy - 100*u, cx + 112*u, cy + 22*u, cx, cy + 142*u, cx - 112*u, cy + 22*u, cx - 120*u, cy - 100*u)
    d.polygon(pts2, fill=A)
    if coracao:
        r = 42*u
        d.ellipse(p(cx - 2*r, cy - 70*u, cx, cy - 70*u + 2*r), fill=BR)
        d.ellipse(p(cx, cy - 70*u, cx + 2*r, cy - 70*u + 2*r), fill=BR)
        d.polygon(p(cx - 2*r + 4*u, cy - 70*u + r + 15*u, cx + 2*r - 4*u, cy - 70*u + r + 15*u, cx, cy + 90*u), fill=BR)
    else:
        d.line(p(cx - 60*u, cy, cx - 15*u, cy + 50*u, cx + 70*u, cy - 55*u), fill=BR, width=int(26*u*S), joint='curve')

def coracao(d, cx, cy, u, A, B): escudo(d, cx, cy, u, A, B, True)

def cruz(d, cx, cy, u, A, B):
    d.rounded_rectangle(p(cx - 160*u, cy - 160*u, cx + 160*u, cy + 160*u), radius=int(48*u*S), fill=BR)
    d.rounded_rectangle(p(cx - 38*u, cy - 110*u, cx + 38*u, cy + 110*u), radius=int(14*u*S), fill=(239, 68, 68))
    d.rounded_rectangle(p(cx - 110*u, cy - 38*u, cx + 110*u, cy + 38*u), radius=int(14*u*S), fill=(239, 68, 68))
    d.arc(p(cx + 60*u, cy + 40*u, cx + 220*u, cy + 200*u), 180, 330, fill=A, width=int(14*u*S))
    d.ellipse(p(cx + 170*u, cy + 60*u, cx + 220*u, cy + 110*u), fill=A)

def cracha(d, cx, cy, u, A, B):
    d.line(p(cx - 60*u, cy - 200*u, cx - 20*u, cy - 120*u), fill=B, width=int(14*u*S))
    d.line(p(cx + 60*u, cy - 200*u, cx + 20*u, cy - 120*u), fill=B, width=int(14*u*S))
    d.rounded_rectangle(p(cx - 125*u, cy - 130*u, cx + 125*u, cy + 175*u), radius=int(26*u*S), fill=BR)
    d.rounded_rectangle(p(cx - 30*u, cy - 115*u, cx + 30*u, cy - 100*u), radius=int(7*u*S), fill=CINZA)
    d.ellipse(p(cx - 55*u, cy - 80*u, cx + 55*u, cy + 30*u), fill=A)
    d.ellipse(p(cx - 22*u, cy - 60*u, cx + 22*u, cy - 16*u), fill=BR)
    d.pieslice(p(cx - 40*u, cy - 10*u, cx + 40*u, cy + 60*u), 180, 360, fill=BR)
    d.rounded_rectangle(p(cx - 80*u, cy + 60*u, cx + 80*u, cy + 78*u), radius=int(9*u*S), fill=TINTA)
    d.rounded_rectangle(p(cx - 60*u, cy + 100*u, cx + 60*u, cy + 114*u), radius=int(7*u*S), fill=CINZA)
    d.rounded_rectangle(p(cx - 70*u, cy + 132*u, cx + 70*u, cy + 146*u), radius=int(7*u*S), fill=CINZA)

def notebook(d, cx, cy, u, A, B):
    d.rounded_rectangle(p(cx - 165*u, cy - 140*u, cx + 165*u, cy + 80*u), radius=int(18*u*S), fill=BR)
    d.rounded_rectangle(p(cx - 145*u, cy - 120*u, cx + 145*u, cy + 60*u), radius=int(10*u*S), fill=A)
    d.polygon(p(cx - 205*u, cy + 95*u, cx + 205*u, cy + 95*u, cx + 180*u, cy + 130*u, cx - 180*u, cy + 130*u), fill=CINZA)
    d.rounded_rectangle(p(cx - 205*u, cy + 80*u, cx + 205*u, cy + 98*u), radius=int(8*u*S), fill=BR)
    d.ellipse(p(cx - 110*u, cy - 90*u, cx - 40*u, cy - 20*u), fill=BR)
    for i in range(3):
        d.rounded_rectangle(p(cx - 20*u, cy - 85*u + i*30*u, cx + 115*u - i*25*u, cy - 70*u + i*30*u), radius=int(7*u*S), fill=BR)
    d.rounded_rectangle(p(cx - 110*u, cy + 10*u, cx + 20*u, cy + 40*u), radius=int(10*u*S), fill=B)

def celular(d, cx, cy, u, A, B):
    d.rounded_rectangle(p(cx - 95*u, cy - 180*u, cx + 95*u, cy + 180*u), radius=int(32*u*S), fill=TINTA)
    d.rounded_rectangle(p(cx - 80*u, cy - 160*u, cx + 80*u, cy + 160*u), radius=int(22*u*S), fill=BR)
    d.ellipse(p(cx - 50*u, cy - 120*u, cx + 50*u, cy - 20*u), outline=A, width=int(10*u*S))
    d.ellipse(p(cx - 18*u, cy - 95*u, cx + 18*u, cy - 59*u), fill=A)
    d.pieslice(p(cx - 32*u, cy - 55*u, cx + 32*u, cy - 5*u), 180, 360, fill=A)
    d.rounded_rectangle(p(cx - 55*u, cy + 20*u, cx + 55*u, cy + 60*u), radius=int(14*u*S), fill=B)
    d.rounded_rectangle(p(cx - 45*u, cy + 85*u, cx + 45*u, cy + 99*u), radius=int(7*u*S), fill=CINZA)
    d.ellipse(p(cx + 70*u, cy + 90*u, cx + 170*u, cy + 190*u), fill=B)
    d.line(p(cx + 98*u, cy + 140*u, cx + 115*u, cy + 158*u, cx + 145*u, cy + 120*u), fill=BR, width=int(10*u*S), joint='curve')

def capacete(d, cx, cy, u, A, B):
    d.pieslice(p(cx - 150*u, cy - 140*u, cx + 150*u, cy + 160*u), 180, 360, fill=A)
    d.rounded_rectangle(p(cx - 25*u, cy - 145*u, cx + 25*u, cy + 10*u), radius=int(12*u*S), fill=B)
    d.rounded_rectangle(p(cx - 195*u, cy, cx + 195*u, cy + 40*u), radius=int(20*u*S), fill=BR)
    d.polygon(p(cx + 70*u, cy + 175*u, cx + 170*u, cy + 175*u, cx + 135*u, cy + 70*u, cx + 105*u, cy + 70*u), fill=(251, 146, 60))
    d.rectangle(p(cx + 88*u, cy + 125*u, cx + 152*u, cy + 140*u), fill=BR)
    d.rounded_rectangle(p(cx - 150*u, cy + 90*u, cx + 40*u, cy + 175*u), radius=int(16*u*S), fill=BR)
    d.line(p(cx - 120*u, cy + 132*u, cx - 85*u, cy + 152*u, cx - 30*u, cy + 110*u), fill=B, width=int(12*u*S), joint='curve')

def cadeado(d, cx, cy, u, A, B):
    d.arc(p(cx - 85*u, cy - 175*u, cx + 85*u, cy - 5*u), 180, 360, fill=BR, width=int(30*u*S))
    d.rectangle(p(cx - 85*u, cy - 92*u, cx - 55*u, cy - 10*u), fill=BR); d.rectangle(p(cx + 55*u, cy - 92*u, cx + 85*u, cy - 10*u), fill=BR)
    d.rounded_rectangle(p(cx - 140*u, cy - 30*u, cx + 140*u, cy + 165*u), radius=int(30*u*S), fill=A)
    d.ellipse(p(cx - 26*u, cy + 30*u, cx + 26*u, cy + 82*u), fill=TINTA)
    d.polygon(p(cx - 14*u, cy + 70*u, cx + 14*u, cy + 70*u, cx + 20*u, cy + 125*u, cx - 20*u, cy + 125*u), fill=TINTA)

def camiseta(d, cx, cy, u, A, B):
    d.polygon(p(cx - 70*u, cy - 160*u, cx - 190*u, cy - 100*u, cx - 145*u, cy - 10*u, cx - 105*u, cy - 35*u, cx - 105*u, cy + 170*u,
                cx + 105*u, cy + 170*u, cx + 105*u, cy - 35*u, cx + 145*u, cy - 10*u, cx + 190*u, cy - 100*u, cx + 70*u, cy - 160*u), fill=BR)
    d.pieslice(p(cx - 70*u, cy - 210*u, cx + 70*u, cy - 110*u), 0, 180, fill=A)
    d.rectangle(p(cx - 105*u, cy + 40*u, cx + 105*u, cy + 70*u), fill=A)
    d.ellipse(p(cx + 30*u, cy - 70*u, cx + 70*u, cy - 30*u), fill=B)

def loja(d, cx, cy, u, A, B):
    d.rectangle(p(cx - 165*u, cy - 70*u, cx + 165*u, cy + 165*u), fill=BR)
    for i in range(6):
        x = cx - 180*u + i*60*u
        d.pieslice(p(x, cy - 110*u, x + 60*u, cy - 40*u), 0, 180, fill=A if i % 2 == 0 else BR)
        d.rectangle(p(x, cy - 145*u, x + 60*u, cy - 75*u), fill=A if i % 2 == 0 else BR)
    d.rounded_rectangle(p(cx - 140*u, cy - 20*u, cx - 10*u, cy + 165*u), radius=int(8*u*S), fill=(186, 230, 253))
    d.rounded_rectangle(p(cx + 20*u, cy - 20*u, cx + 140*u, cy + 70*u), radius=int(8*u*S), fill=(186, 230, 253))
    d.rounded_rectangle(p(cx + 30*u, cy + 90*u, cx + 130*u, cy + 130*u), radius=int(10*u*S), fill=B)

DESENHOS = dict(relogio=relogio, calendario=calendario, lua=lua, cafe=cafe, praia=praia, moedas=moedas, contracheque=contracheque,
                balanca=balanca, onibus=onibus, documento=documento, caixa=caixa, escudo=escudo, coracao=coracao, cruz=cruz,
                cracha=cracha, notebook=notebook, celular=celular, capacete=capacete, cadeado=cadeado, camiseta=camiseta, loja=loja)

# ---------------------------------------------------------------- montagem
def fundo(cat):
    c1, c2, A, B = CORES[cat]
    im = Image.new('RGB', (W*S, H*S)); d = ImageDraw.Draw(im)
    for y in range(H*S):
        t = y / (H*S); d.line([(0, y), (W*S, y)], fill=tuple(int(c1[i] + (c2[i] - c1[i])*t) for i in range(3)))
    luz = Image.new('L', (W*S, H*S), 0); dl = ImageDraw.Draw(luz)
    dl.ellipse(p(560, -260, 1320, 500), fill=60); dl.ellipse(p(-220, 380, 420, 900), fill=28)
    luz = luz.filter(ImageFilter.GaussianBlur(60*S))
    im = Image.composite(Image.new('RGB', im.size, tuple(min(255, int(v*1.6) + 30) for v in c1)), im, luz)
    d = ImageDraw.Draw(im)
    for gx in range(0, 7):
        for gy in range(0, 4):
            x, y = 70 + gx*26, 470 + gy*26
            d.ellipse(p(x - 2.5, y - 2.5, x + 2.5, y + 2.5), fill=tuple(min(255, v + 45) for v in c1))
    return im, A, B

def desenho(im, slug, cat, cx=875, cy=322, u=1.0):
    A, B = CORES[cat][2], CORES[cat][3]
    nome = MOTIVO.get(slug, PADRAO[cat])
    camada = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(camada)
    # círculo de apoio atrás do desenho
    base = Image.new('RGBA', im.size, (0, 0, 0, 0)); db = ImageDraw.Draw(base)
    db.ellipse(p(cx - 235*u, cy - 235*u, cx + 235*u, cy + 235*u), fill=(255, 255, 255, 26))
    db.ellipse(p(cx - 190*u, cy - 190*u, cx + 190*u, cy + 190*u), fill=(255, 255, 255, 20))
    im.paste(base, (0, 0), base)
    f = DESENHOS[nome]
    if nome == 'calendario': f(d, cx, cy, u, A, B, slug)
    elif nome == 'lua': f(d, cx, cy, u, A, B, (0, 0, 0, 0))
    else: f(d, cx, cy, u, A, B)
    a = camada.split()[3].point(lambda v: int(v*0.35)).filter(ImageFilter.GaussianBlur(14*S))
    deslocada = Image.new('L', im.size, 0); deslocada.paste(a, (0, int(14*S)))
    im.paste(Image.new('RGB', im.size, (2, 6, 23)), (0, 0), deslocada)
    im.paste(camada, (0, 0), camada)

def caber(d, txt, peso, tam_max, tam_min, larg):
    t = tam_max
    while t > tam_min and d.textlength(txt, font=fonte(peso, t)) > larg*S: t -= 4
    return fonte(peso, t), t

def quebra(d, txt, f, larg):
    ls, cur = [], ''
    for w in txt.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= larg*S: cur = t
        else: ls.append(cur); cur = w
    ls.append(cur); return ls

def selo(d, x, y, txt, cor):
    f = fonte('Bold', 20); w = d.textlength(txt.upper(), font=f) / S
    d.rounded_rectangle(p(x, y, x + w + 32, y + 40), radius=20*S, fill=cor)
    d.text(tuple(p(x + 16, y + 20)), txt.upper(), font=f, fill=TINTA, anchor='lm')

def marca(d, y=560):
    d.text(tuple(p(70, y)), 'NEXUM RH', font=fonte('ExtraBold', 26), fill=BR, anchor='lm')
    w = d.textlength('NEXUM RH', font=fonte('ExtraBold', 26)) / S
    d.rectangle(p(70 + w + 12, y - 13, 70 + w + 14, y + 13), fill=(96, 165, 250))
    d.text(tuple(p(70 + w + 26, y)), 'Guia trabalhista', font=fonte('Medium', 24), fill=(203, 220, 255), anchor='lm')

def capa(a):
    """Imagem de destaque: ilustração + número-chave do tema."""
    im, A, B = fundo(a['cat']); desenho(im, a['slug'], a['cat']); d = ImageDraw.Draw(im)
    grande, legenda = FATO.get(a['slug'], (a['cat'], ''))
    selo(d, 70, 70, a['cat'], A)
    f, t = caber(d, grande, 'ExtraBold', 150, 64, 560)
    d.text(tuple(p(66, 300)), grande, font=f, fill=BR, anchor='ls')
    fl = fonte('Medium', 34); y = 360
    for l in quebra(d, legenda, fl, 540)[:3]:
        d.text(tuple(p(70, y)), l, font=fl, fill=(226, 232, 255), anchor='ls'); y += 46
    marca(d)
    return im.resize((W, H), Image.LANCZOS)

def compartilhar(a=None, cat='Jornada e ponto', titulo='', slug='escala-5x2-jornada-42-horas', etiqueta=None):
    """Imagem para WhatsApp e Google: título + ilustração."""
    if a: cat, titulo, slug = a['cat'], a['titulo'], a['slug']
    im, A, B = fundo(cat); desenho(im, slug, cat, cx=930, cy=330, u=0.92); d = ImageDraw.Draw(im)
    selo(d, 70, 70, etiqueta or cat, A)
    for t in (58, 54, 50, 46, 42, 38):
        f = fonte('ExtraBold', t); ls = quebra(d, titulo, f, 600)
        if len(ls) <= 5: break
    y = 150 + t
    for l in ls[:5]:
        d.text(tuple(p(70, y)), l, font=f, fill=BR, anchor='ls'); y += int(t*1.18)
    marca(d)
    return im.resize((W, H), Image.LANCZOS)

def gerar(ART, raiz, guia_titulo, guia_etiqueta):
    pasta = os.path.join(raiz, 'guia', 'img'); pc = os.path.join(pasta, 'capa'); os.makedirs(pc, exist_ok=True)
    for a in ART:
        c = capa(a)
        c.save(os.path.join(pc, a['slug'] + '.webp'), 'WEBP', quality=82, method=6)
        c.resize((720, 378), Image.LANCZOS).save(os.path.join(pc, a['slug'] + '-p.webp'), 'WEBP', quality=80, method=6)
        compartilhar(a).save(os.path.join(pasta, a['slug'] + '.png'), optimize=True)
    compartilhar(titulo=guia_titulo, etiqueta=guia_etiqueta).save(os.path.join(pasta, 'guia.png'), optimize=True)
