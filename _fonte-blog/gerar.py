# Gera o Guia trabalhista do site de vendas: blog.html (página inicial do guia),
# guia/<slug>.html (uma página por artigo), guia/img/<slug>.png (imagem de compartilhamento)
# e atualiza o sitemap.xml.
# Uso: python3 _fonte-blog/gerar.py   (a partir da raiz do repositório)
import html, json, math, os, re, sys, unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
from artigos import ART, HOJE  # noqa: E402

SITE = 'https://vendas.nexumdp.com.br'
TESTE = 'https://rh.nexumdp.com.br/#criar'
CATS = ['Jornada e ponto', 'Férias', 'Salário e benefícios', 'Contratação', 'Desligamento',
        'Licenças e estabilidade', 'Saúde e segurança', 'Regras gerais']
CAT_SLUG = {c: re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFD', c.lower()).encode('ascii', 'ignore').decode()).strip('-') for c in CATS}
MESES = ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro']

def data_br(iso):
    a, m, d = iso.split('-'); return '%s/%s/%s' % (d, m, a)

def data_ext(iso):
    a, m, d = iso.split('-'); return '%d de %s de %s' % (int(d), MESES[int(m) - 1], a)

e = lambda s: html.escape(s, quote=True)

# ---------------------------------------------------------------- pedaços do blog.html atual
ORIG = open(os.path.join(RAIZ, 'blog.html'), encoding='utf-8').read()
if '<!-- AC41 -->' not in ORIG:
    # blog.html já foi gerado antes: os pedaços ficam guardados aqui
    ORIG = open(os.path.join(AQUI, 'pedacos.html'), encoding='utf-8').read()
else:
    open(os.path.join(AQUI, 'pedacos.html'), 'w', encoding='utf-8').write(ORIG)
ICONES = re.search(r'<link rel="icon"[^>]*><link rel="apple-touch-icon"[^>]*>', ORIG).group(0)
AC41 = ORIG[ORIG.index('<!-- AC41 -->'):ORIG.index('<!-- /AC41 -->') + len('<!-- /AC41 -->')]
i = ORIG.index('LOTE 38 (Site)'); i = ORIG.rindex('<script>', 0, i)
L38 = ORIG[i:ORIG.index('</script>', i) + len('</script>')]
LOGO = re.search(r'<svg width="30" height="27".*?</svg>', ORIG, re.S).group(0)

# ---------------------------------------------------------------- ícones (traço, sem emojis)
def svg(p, s=18, cls=''):
    return ('<svg class="ic %s" width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>') % (cls, s, s, p)
I = {
    'cal': '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
    'rel': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    'lei': '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5z"/><path d="M8 7h8M8 11h6"/>',
    'ok': '<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>',
    'busca': '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    'ext': '<path d="M14 4h6v6M20 4l-9 9"/><path d="M19 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1h5"/>',
    'seta': '<path d="M5 12h14M13 6l6 6-6 6"/>',
    'link': '<path d="M10 13a5 5 0 0 0 7 0l3-3a5 5 0 0 0-7-7l-1 1"/><path d="M14 11a5 5 0 0 0-7 0l-3 3a5 5 0 0 0 7 7l1-1"/>',
    'share': '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.6 13.5 6.8 4M15.4 6.5l-6.8 4"/>',
    'lista': '<path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/>',
    'estrela': '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
    'alerta': '<path d="M12 3 2 20h20z"/><path d="M12 10v4M12 17h.01"/>',
    'pergunta': '<circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6V14M12 17h.01"/>',
    'raio': '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
}
WA = ('<svg class="ic" width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>')

# ---------------------------------------------------------------- chamadas para o teste grátis (só o que o sistema faz)
CTA = {
    'escala': ('Troque a escala de todo mundo sem planilha', 'O Assistente da 5x2 do NEXUM RH mostra quem está fora da nova jornada, troca a escala em lote com data e manda o aditivo para o funcionário assinar pelo Portal.'),
    'ponto': ('Ponto, horas extras e banco de horas no automático', 'No NEXUM RH o funcionário bate o ponto pelo rosto, com prova de vida e localização. Horas extras, banco de horas e adicional noturno saem calculados, e o sistema avisa quando falta intervalo ou descanso entre jornadas.'),
    'folha': ('Folha calculada com as tabelas de 2026', 'O NEXUM RH calcula a folha com INSS, IRRF e FGTS de 2026, paga o 13º em duas parcelas no prazo e entrega o holerite para o funcionário assinar pelo celular, com foto.'),
    'rescisao': ('Rescisão calculada e no prazo de 10 dias', 'Com o NEXUM RH você calcula a rescisão, gera o termo e a carta de dispensa em 7 modalidades, e o prazo de 10 dias aparece no painel para ninguém esquecer.'),
    'ferias': ('Férias sem esquecer prazo', 'No NEXUM RH o funcionário pede férias e folgas pelo Portal do Colaborador, e o painel avisa quando as férias estão perto de vencer, antes de virar pagamento em dobro.'),
    'licencas': ('Estabilidades e afastamentos sob controle', 'O NEXUM RH guarda estabilidades e afastamentos do INSS, recebe atestados com foto pelo Portal do Colaborador e abona no ponto.'),
    'contrato': ('Contratação organizada do primeiro dia', 'O NEXUM RH tem 28 modelos de contrato e termos da CLT, encaminhamento do exame admissional e assinatura pelo celular, com foto, data e hora.'),
    'saude': ('Saúde e segurança com documentos em ordem', 'No NEXUM RH você encaminha o exame admissional, recebe atestados pelo Portal do Colaborador e acompanha afastamentos e estabilidades em um só lugar.'),
    'geral': ('Documentos com fundamento legal, prontos para assinar', 'O NEXUM RH gera contratos, advertências e suspensões com fundamento legal. O funcionário lê e assina pelo celular, com foto, data, hora e código de integridade.'),
}

# ---------------------------------------------------------------- texto com marcação simples
def inline(t, pre):
    t = e(t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'\[\[([a-z0-9-]+)\|(.+?)\]\]', lambda m: '<a href="%s%s.html">%s</a>' % (pre, m.group(1), m.group(2)), t)
    def ext(m):
        txt, url = m.group(1), html.unescape(m.group(2))
        if url.startswith('http'):
            return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (e(url), txt)
        return '<a href="%s">%s</a>' % (e(url), txt)
    t = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', ext, t)
    return t

def bloco(linhas, pre):
    out, ul = [], []
    def fecha():
        if ul:
            out.append('<ul>' + ''.join('<li>%s</li>' % inline(x, pre) for x in ul) + '</ul>'); ul.clear()
    for l in linhas:
        if l.startswith('- '): ul.append(l[2:])
        else: fecha(); out.append('<p>%s</p>' % inline(l, pre))
    fecha()
    return '\n'.join(out)

def puro(t):
    t = re.sub(r'\*\*(.+?)\*\*', r'\1', t)
    t = re.sub(r'\[\[[a-z0-9-]+\|(.+?)\]\]', r'\1', t)
    return re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', t)

def sid(t):
    return re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFD', t.lower()).encode('ascii', 'ignore').decode()).strip('-')[:60]

def palavras(a):
    txt = ' '.join([a['lead']] + a['resumo'] + [' '.join(c) for _, c in a['secoes']] + [p + ' ' + r for p, r in a['faq']])
    return len(puro(txt).split())

for a in ART:
    a['min'] = max(2, math.ceil(palavras(a) / 200))
    a['upd'] = HOJE
POR_SLUG = {a['slug']: a for a in ART}

# ---------------------------------------------------------------- CSS
CSS = """:root{--navy:#061A4B;--navy2:#0A2A72;--blue:#1F5FE8;--blue-d:#1749BE;--sky:#36A3FF;--paper:#F5F7FC;--ink:#0E1A4A;--ink2:#46507A;--ink3:#7A83A3;--line:#E2E7F2;--ok:#0F8A5F;--warn:#9A5B00;--fd:'Bricolage Grotesque',ui-sans-serif,system-ui,sans-serif;--ft:'Figtree',ui-sans-serif,system-ui,sans-serif}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;font-family:var(--ft);color:var(--ink);background:#fff;font-size:17px;line-height:1.65;-webkit-font-smoothing:antialiased}a{color:var(--blue)}img{max-width:100%}
.w{width:min(1160px,calc(100% - 40px));margin:0 auto}.ic{flex:none;vertical-align:-3px}
.topo{position:sticky;top:0;z-index:30;background:rgba(255,255,255,.94);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}.topo .w{display:flex;align-items:center;gap:18px;height:68px}
.lg{display:flex;align-items:center;gap:8px;text-decoration:none;color:var(--ink);font-family:var(--fd);font-weight:800;font-size:20px}.lg i{width:1.5px;height:18px;background:var(--blue)}.sp{flex:1}
.nv{font-weight:600;color:var(--ink);text-decoration:none}.nv.on{color:var(--blue)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;height:48px;padding:0 22px;border-radius:12px;font-weight:700;font-size:16px;text-decoration:none;border:0;cursor:pointer;background:var(--blue);color:#fff;font-family:inherit}.btn:hover{background:var(--blue-d)}.btn.ln{background:#fff;color:var(--ink);border:1.5px solid var(--line)}.btn.ln:hover{border-color:var(--blue);color:var(--blue)}.btn.br{background:#fff;color:var(--navy)}.btn.br:hover{background:#EAF1FF}.btn.sm{height:40px;padding:0 14px;font-size:15px;border-radius:10px}
h1,h2,h3{font-family:var(--fd);letter-spacing:-.02em;line-height:1.15}
.chip{display:inline-flex;align-items:center;gap:6px;background:#EAF1FF;color:var(--blue-d);border-radius:999px;padding:4px 12px;font-size:13.5px;font-weight:700;text-decoration:none}.chip.nw{background:#E3F6EE;color:var(--ok)}
.rod{padding:30px 0;color:var(--ink3);font-size:14px;border-top:1px solid var(--line)}.rod .w{display:flex;gap:18px;flex-wrap:wrap}.rod a{color:var(--ink2);text-decoration:none}.rod a:hover{color:var(--blue)}
.fim{background:linear-gradient(140deg,var(--navy2),var(--navy));color:#fff;padding:72px 0;text-align:center}.fim h2{font-size:clamp(28px,3.6vw,40px);margin:0 0 12px}.fim p{color:#C8D7FF;max-width:640px;margin:0 auto 26px;font-size:18px}.fim .acoes{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}
.aviso-leg{color:var(--ink3);font-size:14px;line-height:1.55}
.card{display:flex;flex-direction:column;gap:8px;background:#fff;border:1px solid var(--line);border-radius:18px;padding:22px;text-decoration:none;color:var(--ink);transition:border-color .15s,box-shadow .15s,transform .15s}.card:hover{border-color:#B9CCF7;box-shadow:0 10px 30px -18px rgba(6,26,75,.35);transform:translateY(-2px)}
.card .ct{font-size:13px;font-weight:700;color:var(--blue-d);text-transform:uppercase;letter-spacing:.04em;display:flex;gap:8px;align-items:center}.card h3{font-size:19px;margin:0}.card p{margin:0;color:var(--ink2);font-size:15.5px;line-height:1.5;flex:1}.card .mt{display:flex;justify-content:space-between;align-items:center;color:var(--ink3);font-size:14px;margin-top:6px}.card .mt b{color:var(--blue);display:inline-flex;gap:6px;align-items:center;font-weight:700}
.g3{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
@media(max-width:900px){.g3{grid-template-columns:1fr 1fr}}@media(max-width:620px){.g3{grid-template-columns:1fr}.topo .esc{display:none}}
"""

CSS_ART = """
#prog{position:fixed;top:0;left:0;height:3px;width:0;background:var(--blue);z-index:40}
.ah{background:var(--paper);border-bottom:1px solid var(--line);padding:30px 0 40px}.trilha{display:flex;flex-wrap:wrap;gap:6px;align-items:center;font-size:14px;color:var(--ink3);margin-bottom:22px}.trilha a{color:var(--ink2);text-decoration:none}.trilha a:hover{color:var(--blue)}
.ah .chips{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:14px}.ah h1{font-size:clamp(32px,4.6vw,50px);margin:0 0 14px;max-width:860px}.ah .lead{font-size:20px;color:var(--ink2);max-width:780px;margin:0 0 20px}
.meta{display:flex;flex-wrap:wrap;gap:10px 22px;color:var(--ink2);font-size:15px}.meta span{display:inline-flex;gap:7px;align-items:center}.meta .ic{color:var(--blue)}
.ag{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:56px;padding:44px 0 20px;align-items:start}
.corpo{max-width:740px}.corpo h2{font-size:clamp(25px,2.8vw,31px);margin:44px 0 12px;scroll-margin-top:90px}.corpo p{margin:0 0 16px}.corpo ul{margin:0 0 18px;padding-left:22px}.corpo li{margin:0 0 8px}.corpo li::marker{color:var(--blue)}
.resumo{background:#F0F5FF;border:1px solid #D6E2FB;border-radius:18px;padding:22px 24px;margin:0 0 8px}.resumo h2{font-size:19px!important;margin:0 0 12px!important;display:flex;gap:8px;align-items:center}.resumo ul{list-style:none;padding:0;margin:0}.resumo li{display:flex;gap:10px;margin:0 0 9px;line-height:1.5}.resumo li .ic{color:var(--ok);margin-top:3px}
.cta-m{display:flex;gap:18px;align-items:center;background:linear-gradient(140deg,var(--navy2),var(--navy));color:#fff;border-radius:18px;padding:24px 26px;margin:34px 0}.cta-m h3{font-size:20px;margin:0 0 6px}.cta-m p{margin:0!important;color:#C8D7FF;font-size:15.5px;line-height:1.5}.cta-m .btn{flex:none}
.faq details{border:1px solid var(--line);border-radius:14px;padding:4px 18px;margin:0 0 10px;background:#fff}.faq summary{font-weight:700;cursor:pointer;padding:12px 0;list-style:none;display:flex;justify-content:space-between;gap:14px}.faq summary::-webkit-details-marker{display:none}.faq summary::after{content:"+";font-size:22px;line-height:1;color:var(--blue)}.faq details[open] summary::after{content:"\\2212"}.faq details p{color:var(--ink2);margin:0 0 14px}
.fonte{border:1px solid var(--line);border-left:4px solid var(--blue);border-radius:14px;padding:20px 22px;margin:36px 0 18px}.fonte h2{font-size:19px!important;margin:0 0 6px!important;display:flex;gap:8px;align-items:center}.fonte p{margin:0 0 10px;color:var(--ink2);font-size:15.5px}.fonte ul{list-style:none;padding:0;margin:0}.fonte li{margin:0 0 6px}.fonte a{display:inline-flex;gap:6px;align-items:center;font-weight:600;text-decoration:none}.fonte a:hover{text-decoration:underline}
.comp{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:24px 0}.comp span{font-weight:700;color:var(--ink2);margin-right:4px}.comp .btn.wa{background:#1FA855}.comp .btn.wa:hover{background:#178A45}
.lado{position:sticky;top:92px;display:flex;flex-direction:column;gap:18px}.toc{border:1px solid var(--line);border-radius:16px;padding:18px}.toc b{display:flex;gap:8px;align-items:center;font-size:14px;text-transform:uppercase;letter-spacing:.05em;color:var(--ink3);margin-bottom:10px}.toc a{display:block;padding:6px 10px;border-radius:8px;color:var(--ink2);text-decoration:none;font-size:15px;line-height:1.35;border-left:2px solid transparent}.toc a:hover{background:var(--paper);color:var(--ink)}.toc a.on{color:var(--blue-d);background:#F0F5FF;border-left-color:var(--blue)}
.cta-l{background:var(--paper);border-radius:16px;padding:20px}.cta-l h3{font-size:18px;margin:0 0 8px}.cta-l p{margin:0 0 14px;color:var(--ink2);font-size:15px;line-height:1.5}.cta-l .btn{width:100%}.cta-l small{display:block;margin-top:8px;color:var(--ink3);font-size:13px;text-align:center}
.rel{padding:40px 0 64px}.rel h2{font-size:clamp(25px,3vw,32px);margin:0 0 18px}
@media(max-width:980px){.ag{grid-template-columns:1fr;gap:10px}.lado{position:static}.toc{display:none}}
@media(max-width:620px){.cta-m{flex-direction:column;align-items:flex-start}.ah .lead{font-size:18px}}
"""

CSS_HUB = """
.hero{background:radial-gradient(1200px 400px at 80% -10%,rgba(54,163,255,.25),transparent),linear-gradient(140deg,var(--navy2),var(--navy));color:#fff;padding:64px 0 56px}.hero .tag{display:inline-flex;gap:8px;align-items:center;background:rgba(255,255,255,.12);border-radius:999px;padding:6px 14px;font-weight:600;font-size:14px;margin-bottom:18px}
.hero h1{font-size:clamp(36px,5vw,58px);margin:0 0 14px;max-width:820px}.hero p{color:#C8D7FF;font-size:20px;max-width:680px;margin:0 0 26px}
.busca{position:relative;max-width:720px}.busca input{width:100%;height:60px;border:0;border-radius:16px;padding:0 20px 0 54px;font:inherit;font-size:18px;color:var(--ink);box-shadow:0 18px 40px -18px rgba(0,0,0,.45)}.busca input:focus{outline:3px solid var(--sky)}.busca .ic{position:absolute;left:18px;top:19px;color:var(--ink3)}.busca kbd{position:absolute;right:16px;top:18px;border:1px solid var(--line);border-radius:6px;padding:1px 7px;font-size:13px;color:var(--ink3);background:#fff;font-family:inherit}
.pop{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px;align-items:center}.pop span{color:#C8D7FF;font-size:14px;margin-right:4px}.pop button{all:unset;cursor:pointer;background:rgba(255,255,255,.12);color:#fff;border-radius:999px;padding:6px 14px;font-size:14px;font-weight:600}.pop button:hover{background:rgba(255,255,255,.22)}
.num{display:flex;gap:28px;flex-wrap:wrap;margin-top:30px;color:#C8D7FF;font-size:15px}.num b{display:block;color:#fff;font-family:var(--fd);font-size:28px}
.sec{padding:56px 0}.sec.cz{background:var(--paper)}.sec h2{font-size:clamp(27px,3.2vw,36px);margin:0 0 8px}.sec .sub{color:var(--ink2);margin:0 0 26px}
.dest{display:grid;grid-template-columns:1.25fr 1fr;gap:18px}.dest .grande{background:linear-gradient(140deg,var(--navy2),var(--navy));color:#fff;border:0;padding:30px;justify-content:flex-end;min-height:300px}.dest .grande .ct{color:#9CC4FF}.dest .grande h3{font-size:clamp(24px,2.6vw,32px)}.dest .grande p{color:#C8D7FF;font-size:17px;flex:0}.dest .grande .mt{color:#9CC4FF}.dest .grande .mt b{color:#fff}.dest .pequenos{display:grid;gap:14px}.dest .pequenos .card{padding:18px}.dest .pequenos .card h3{font-size:17px}
.abas{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 22px}.abas button{all:unset;cursor:pointer;border:1.5px solid var(--line);border-radius:999px;padding:8px 16px;font-weight:600;font-size:15px;color:var(--ink2);background:#fff}.abas button:hover{border-color:var(--blue);color:var(--blue)}.abas button.on{background:var(--ink);border-color:var(--ink);color:#fff}.abas button i{font-style:normal;opacity:.6;margin-left:4px}
#res{display:none}#res.on{display:block}#res .vazio{border:1px dashed var(--line);border-radius:16px;padding:26px;color:var(--ink2)}mark{background:#FFE89A;color:inherit;border-radius:3px;padding:0 1px}
.cta-b{display:flex;gap:24px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:20px;padding:28px 30px;margin-top:34px}.cta-b h3{font-size:22px;margin:0 0 6px}.cta-b p{margin:0;color:var(--ink2)}.cta-b .btn{flex:none}
@media(max-width:900px){.dest{grid-template-columns:1fr}}@media(max-width:620px){.cta-b{flex-direction:column;align-items:flex-start}.busca kbd{display:none}.hero{padding:44px 0 40px}}
"""

FONTES_G = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700;12..96,800&family=Figtree:wght@400;500;600;700&display=swap" rel="stylesheet">')

def topo(pre):
    return ('<header class="topo"><div class="w"><a class="lg" href="%s./" aria-label="NEXUM RH">%sNEXUM<i></i>RH</a><span class="sp"></span>'
            '<a class="esc nv" href="%s./#planos">Planos</a><a class="esc nv on" href="%sblog.html">Guia trabalhista</a>'
            '<a class="btn" href="%s">Testar grátis</a></div></header>') % (pre, LOGO, pre, pre, TESTE)

def rodape(pre):
    links = [('segmento-lojas-de-celular.html', 'Lojas de celular'), ('segmento-farmacias.html', 'Farmácias'), ('segmento-restaurantes.html', 'Restaurantes e lanchonetes'),
             ('segmento-supermercados.html', 'Supermercados'), ('segmento-varejo-e-moda.html', 'Varejo e moda'), ('segmento-redes-com-varias-lojas.html', 'Redes com várias lojas'),
             ('fim-da-escala-6x1.html', 'Fim da escala 6x1'), ('blog.html', 'Guia trabalhista'), ('./', 'Início')]
    return ('<footer class="rod"><div class="w"><span>NEXUM RH · Foz do Iguaçu/PR</span><span class="sp"></span>%s</div></footer>'
            % ''.join('<a href="%s%s">%s</a>' % (pre, h, t) for h, t in links))

def cabeca(titulo, desc, canon, img, tipo, extra_css, ld):
    return ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            '<title>%s</title>\n<meta name="description" content="%s"><link rel="canonical" href="%s"><meta name="robots" content="index,follow,max-image-preview:large">\n'
            '<meta property="og:type" content="%s"><meta property="og:site_name" content="NEXUM RH"><meta property="og:locale" content="pt_BR"><meta property="og:title" content="%s">'
            '<meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="%s"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="%s"><meta name="twitter:description" content="%s"><meta name="twitter:image" content="%s">\n'
            '%s%s<meta name="theme-color" content="#061A4B">\n<style>%s%s</style>\n%s\n%s\n</head>') % (
        e(titulo), e(desc), canon, tipo, e(titulo), e(desc), canon, img, e(titulo), e(desc), img,
        ICONES, FONTES_G, CSS, extra_css, ''.join('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False).replace('</', '<\\/') for x in ld), AC41)

ORG = {'@type': 'Organization', 'name': 'NEXUM RH', 'url': SITE + '/'}

def cartao(a, pre, classe='card'):
    novo = '<span class="chip nw">Novo</span>' if a['novo'] else ''
    return ('<a class="%s" href="%s%s.html" data-cat="%s"><span class="ct">%s %s</span><h3>%s</h3><p>%s</p>'
            '<span class="mt"><span>%s %d min de leitura</span><b>Ler %s</b></span></a>') % (
        classe, pre, a['slug'], e(a['cat']), e(a['cat']), novo, e(a['titulo']), e(a['desc']), svg(I['rel'], 15), a['min'], svg(I['seta'], 16))

# ---------------------------------------------------------------- página de artigo
def pagina(a):
    pre = '../'
    url = '%s/guia/%s.html' % (SITE, a['slug'])
    img = '%s/guia/img/%s.png' % (SITE, a['slug'])
    titulo = a['titulo'] if len(a['titulo']) <= 52 else a['titulo']
    titulo_tag = titulo + ' | NEXUM RH'
    secoes = [(sid(t), t, c) for t, c in a['secoes']]
    toc = [('resumo', 'Resumo rápido')] + [(s, t) for s, t, _ in secoes]
    if a['faq']: toc.append(('perguntas', 'Perguntas frequentes'))
    toc.append(('fonte-oficial', 'Fonte oficial'))

    ld = [{'@context': 'https://schema.org', '@type': 'Article', 'headline': a['titulo'][:110], 'description': a['desc'], 'image': [img],
           'datePublished': a['pub'], 'dateModified': a['upd'], 'inLanguage': 'pt-BR', 'author': ORG, 'publisher': ORG,
           'mainEntityOfPage': {'@type': 'WebPage', '@id': url}, 'articleSection': a['cat'], 'keywords': a['tags'],
           'citation': [u for _, u in a['fontes']]},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
              {'@type': 'ListItem', 'position': 1, 'name': 'Início', 'item': SITE + '/'},
              {'@type': 'ListItem', 'position': 2, 'name': 'Guia trabalhista', 'item': SITE + '/blog.html'},
              {'@type': 'ListItem', 'position': 3, 'name': a['cat'], 'item': SITE + '/blog.html?tema=' + CAT_SLUG[a['cat']]},
              {'@type': 'ListItem', 'position': 4, 'name': a['titulo'], 'item': url}]}]
    if a['faq']:
        ld.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': p, 'acceptedAnswer': {'@type': 'Answer', 'text': puro(r)}} for p, r in a['faq']]})

    cta_t, cta_p = CTA[a['cta']]
    meio = ('<aside class="cta-m"><div><h3>%s</h3><p>%s</p></div><a class="btn br" href="%s">Testar grátis %s</a></aside>' % (e(cta_t), e(cta_p), TESTE, svg(I['seta'], 16)))
    corpo = ['<section class="resumo" id="resumo"><h2>%s Resumo rápido</h2><ul>%s</ul></section>' % (
        svg(I['raio'], 18), ''.join('<li>%s<span>%s</span></li>' % (svg(I['ok'], 18), inline(x, '')) for x in a['resumo']))]
    for n, (s, t, c) in enumerate(secoes):
        corpo.append('<h2 id="%s">%s</h2>\n%s' % (s, e(t), bloco(c, '')))
        if n == 1 or (len(secoes) < 3 and n == 0): corpo.append(meio)
    if a['faq']:
        corpo.append('<h2 id="perguntas">Perguntas frequentes</h2><div class="faq">%s</div>' % ''.join(
            '<details><summary>%s</summary><p>%s</p></details>' % (e(p), inline(r, '')) for p, r in a['faq']))
    corpo.append(('<section class="fonte" id="fonte-oficial"><h2>%s Fonte oficial</h2><p>Base legal: <b>%s</b>. Regra conferida no texto oficial em %s.</p><ul>%s</ul></section>') % (
        svg(I['lei'], 18), e(a['norma']), data_br(HOJE),
        ''.join('<li><a href="%s" target="_blank" rel="noopener">%s %s</a></li>' % (e(u), e(t), svg(I['ext'], 15)) for t, u in a['fontes'])))
    wa_txt = '%s: %s' % (a['titulo'], url)
    corpo.append(('<div class="comp"><span>Compartilhe com quem cuida do RH:</span><a class="btn sm wa" href="https://wa.me/?text=%s" target="_blank" rel="noopener">%s WhatsApp</a>'
                  '<button class="btn sm ln" type="button" id="copiar">%s Copiar link</button><button class="btn sm ln" type="button" id="partilhar" hidden>%s Compartilhar</button></div>') % (
        e(__import__('urllib.parse').parse.quote(wa_txt)), WA, svg(I['link'], 16), svg(I['share'], 16)))
    corpo.append('<p class="aviso-leg">Conteúdo informativo, em linguagem simples, atualizado em %s. Antes de decidir um caso, confira o texto oficial e a convenção coletiva da sua categoria e, se precisar, fale com um advogado trabalhista ou com o seu contador.</p>' % data_ext(HOJE))

    rel = [x for x in ART if x['cat'] == a['cat'] and x['slug'] != a['slug']]
    rel.sort(key=lambda x: (not x['novo'], x['titulo']))
    if a['slug'] != 'escala-5x2-jornada-42-horas':
        rel = [POR_SLUG['escala-5x2-jornada-42-horas']] + [x for x in rel if x['slug'] != 'escala-5x2-jornada-42-horas']
    rel = rel[:3]

    chips = '<a class="chip" href="../blog.html?tema=%s">%s</a>' % (CAT_SLUG[a['cat']], e(a['cat']))
    if a['novo']: chips += '<span class="chip nw">%s Novo em 2026</span>' % svg(I['estrela'], 14)
    h = [cabeca(titulo_tag, a['desc'], url, img, 'article', CSS_ART, ld),
         '<body><div id="prog" aria-hidden="true"></div>', topo(pre), '<main>',
         '<header class="ah"><div class="w"><nav class="trilha" aria-label="Você está em"><a href="../">Início</a><span>/</span><a href="../blog.html">Guia trabalhista</a><span>/</span><a href="../blog.html?tema=%s">%s</a></nav>' % (CAT_SLUG[a['cat']], e(a['cat'])),
         '<div class="chips">%s</div><h1>%s</h1><p class="lead">%s</p>' % (chips, e(a['titulo']), inline(a['lead'], '')),
         '<div class="meta"><span>%s Atualizado em <time datetime="%s">%s</time></span><span>%s %d min de leitura</span><span>%s %s</span></div></div></header>' % (
             svg(I['cal'], 17), a['upd'], data_br(a['upd']), svg(I['rel'], 17), a['min'], svg(I['lei'], 17), e(a['norma'])),
         '<div class="w ag"><article class="corpo">%s</article>' % '\n'.join(corpo),
         '<aside class="lado"><nav class="toc" aria-label="Neste artigo"><b>%s Neste artigo</b>%s</nav>' % (svg(I['lista'], 15), ''.join('<a href="#%s">%s</a>' % (s, e(t)) for s, t in toc)),
         '<div class="cta-l"><h3>%s</h3><p>%s</p><a class="btn" href="%s">Testar grátis por 14 dias</a><small>Sem cartão e sem instalar nada</small></div></aside></div>' % (e(cta_t), e(cta_p), TESTE),
         '<section class="rel"><div class="w"><h2>Leia também</h2><div class="g3">%s</div></div></section>' % ''.join(cartao(x, '') for x in rel),
         ('<section class="fim"><div class="w"><h2>O RH da sua loja seguindo a lei sem esforço</h2><p>Ponto pelo rosto, folha com as tabelas de 2026, escalas da nova jornada e documentos assinados pelo celular. Teste 14 dias grátis, sem cartão.</p>'
          '<div class="acoes"><a class="btn br" href="%s">Testar grátis</a><a class="btn ln" style="background:transparent;color:#fff;border-color:rgba(255,255,255,.4)" href="../blog.html">Ver todos os temas</a></div></div></section>') % TESTE,
         '</main>', rodape(pre), '<script>' + JS_ART + '</script>', L38, '</body></html>']
    return '\n'.join(h)

JS_ART = r"""
(function(){var p=document.getElementById('prog');function f(){var h=document.documentElement,t=h.scrollHeight-h.clientHeight;p.style.width=(t>0?Math.min(100,h.scrollTop/t*100):0)+'%'}addEventListener('scroll',f,{passive:true});f();
var ls=[].slice.call(document.querySelectorAll('.toc a'));if('IntersectionObserver' in window&&ls.length){var vis={};var io=new IntersectionObserver(function(es){es.forEach(function(x){vis[x.target.id]=x.isIntersecting});var a=null;for(var i=0;i<ls.length;i++){var id=ls[i].getAttribute('href').slice(1);if(vis[id]){a=id;break}}if(a)ls.forEach(function(l){l.classList.toggle('on',l.getAttribute('href')==='#'+a)})},{rootMargin:'-80px 0px -60% 0px'});ls.forEach(function(l){var el=document.getElementById(l.getAttribute('href').slice(1));if(el)io.observe(el)})}
var c=document.getElementById('copiar');if(c)c.onclick=function(){var u=location.href.split('#')[0];(navigator.clipboard?navigator.clipboard.writeText(u):Promise.reject()).then(function(){c.lastChild.textContent=' Link copiado'},function(){prompt('Copie o link:',u)})};
var s=document.getElementById('partilhar');if(s&&navigator.share){s.hidden=false;s.onclick=function(){navigator.share({title:document.title,url:location.href.split('#')[0]}).catch(function(){})}}})();
"""

# ---------------------------------------------------------------- página inicial do guia (blog.html)
def norm(t):
    return unicodedata.normalize('NFD', t.lower()).encode('ascii', 'ignore').decode()

def hub():
    url = SITE + '/blog.html'
    img = SITE + '/guia/img/guia.png'
    dados = [{'s': a['slug'], 't': a['titulo'], 'c': a['cat'], 'd': a['desc'], 'm': a['min'], 'n': 1 if a['novo'] else 0,
              'k': norm(' '.join([a['titulo'], a['tags'], a['norma']])), 'r': norm(puro(' '.join([a['lead']] + a['resumo'])))} for a in ART]
    ordem = sorted(ART, key=lambda x: (CATS.index(x['cat']), not x['destaque'], not x['novo'], x['titulo']))
    destaque = POR_SLUG['escala-5x2-jornada-42-horas']
    novidades = [POR_SLUG[s] for s in ['licenca-paternidade', 'feriados', 'imposto-de-renda-na-folha-2026', 'riscos-psicossociais-nr-1']]
    cont = {c: sum(1 for a in ART if a['cat'] == c) for c in CATS}
    ld = [{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Guia trabalhista para o comércio', 'description': 'Leis trabalhistas para o comércio explicadas em linguagem simples, com o artigo da lei e o link oficial.',
           'url': url, 'inLanguage': 'pt-BR', 'dateModified': HOJE, 'publisher': ORG,
           'mainEntity': {'@type': 'ItemList', 'numberOfItems': len(ART), 'itemListElement': [
               {'@type': 'ListItem', 'position': n + 1, 'url': '%s/guia/%s.html' % (SITE, a['slug']), 'name': a['titulo']} for n, a in enumerate(ordem)]}},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
              {'@type': 'ListItem', 'position': 1, 'name': 'Início', 'item': SITE + '/'}, {'@type': 'ListItem', 'position': 2, 'name': 'Guia trabalhista', 'item': url}]}]
    novos = sum(1 for a in ART if a['novo'])
    h = [cabeca('Guia trabalhista para o comércio: leis explicadas | NEXUM RH',
                'Escala 5x2, férias, horas extras, rescisão, feriados, licença-paternidade e mais %d temas da lei trabalhista em linguagem simples, com o artigo da lei e o link oficial.' % (len(ART) - 6),
                url, img, 'website', CSS_HUB, ld),
         '<body>', topo(''), '<main>',
         ('<section class="hero"><div class="w"><span class="tag">%s Guia trabalhista · atualizado em %s</span><h1>Leis trabalhistas para o comércio, sem juridiquês</h1>'
          '<p>As regras que o RH de loja mais consulta, cada uma com o artigo da lei e o link para o texto oficial. Já com a escala 5x2 e as mudanças de 2026.</p>'
          '<div class="busca" role="search">%s<input id="q" type="search" autocomplete="off" placeholder="Pesquise: escala 5x2, férias, rescisão, gestante..." aria-label="Pesquisar no guia"><kbd>/</kbd></div>'
          '<div class="pop"><span>Mais buscados:</span>%s</div>'
          '<div class="num"><span><b>%d</b>temas explicados</span><span><b>%d</b>novidades de 2026</span><span><b>100%%</b>com link oficial</span></div></div></section>') % (
             svg(I['lei'], 15), data_br(HOJE), svg(I['busca'], 22), ''.join('<button type="button" data-q="%s">%s</button>' % (e(q), e(q)) for q in ['escala 5x2', 'férias', 'rescisão', 'horas extras', 'feriados', 'licença-paternidade', 'atestado']),
             len(ART), novos),
         '<section class="sec" id="res" aria-live="polite"><div class="w"><h2 id="res-t">Resultados</h2><p class="sub" id="res-s"></p><div class="g3" id="res-l"></div></div></section>',
         '<div id="normal">',
         ('<section class="sec"><div class="w"><h2>Novidades da lei</h2><p class="sub">O que mudou em 2026 e já está valendo, ou começa em breve.</p><div class="dest">%s<div class="pequenos">%s</div></div></div></section>') % (
             cartao(destaque, 'guia/', 'card grande'), ''.join(cartao(x, 'guia/') for x in novidades)),
         '<section class="sec cz" id="temas"><div class="w"><h2>Todos os temas</h2><p class="sub">Escolha um assunto ou use a busca lá em cima.</p>',
         '<div class="abas" role="tablist">%s</div>' % ('<button type="button" class="on" data-tema="">Todos<i>%d</i></button>' % len(ART) + ''.join(
             '<button type="button" data-tema="%s">%s<i>%d</i></button>' % (CAT_SLUG[c], e(c), cont[c]) for c in CATS)),
         '<div class="g3" id="grade">%s</div>' % ''.join(cartao(a, 'guia/').replace('data-cat="', 'data-tema="%s" data-cat="' % CAT_SLUG[a['cat']], 1) for a in ordem),
         ('<div class="cta-b"><div><h3>No NEXUM RH estas regras já vêm aplicadas</h3><p>A IA do sistema responde citando o artigo, e os alertas de férias vencendo, intervalo curto e horas extras frequentes aparecem sozinhos.</p></div><a class="btn" href="%s">Testar grátis por 14 dias</a></div>' % TESTE),
         '<p class="aviso-leg" style="margin-top:26px">Conteúdo informativo, em linguagem simples. Antes de decidir um caso, confira o texto oficial e a convenção coletiva da sua categoria e, se precisar, fale com um advogado trabalhista ou com o seu contador.</p></div></section>',
         '</div></main>', rodape(''),
         '<script>var GUIA=%s;var CATS=%s;%s</script>' % (json.dumps(dados, ensure_ascii=False, separators=(',', ':')), json.dumps(CAT_SLUG, ensure_ascii=False), JS_HUB),
         L38, '</body></html>']
    return '\n'.join(h)

JS_HUB = r"""
(function(){
var VELHO=location.hash.slice(1);if(VELHO&&GUIA.some(function(a){return a.s===VELHO})){location.replace('guia/'+VELHO+'.html');return}
var q=document.getElementById('q'),res=document.getElementById('res'),rl=document.getElementById('res-l'),rt=document.getElementById('res-t'),rs=document.getElementById('res-s'),normal=document.getElementById('normal');
var SIN={'demissao':'rescisao dispensa','demitir':'rescisao dispensa justa causa','mandar embora':'rescisao dispensa','gravida':'gestante maternidade','pai':'paternidade','mae':'maternidade','6x1':'5x2 escala jornada','escala':'5x2 jornada folga','folga':'repouso dsr 5x2','domingo':'domingos dsr','decimo':'13','13o':'13','moto':'motocicleta periculosidade','motoboy':'motocicleta periculosidade','imposto':'irrf renda','ir':'irrf renda','salario minimo':'minimo 1621','emprestimo':'consignado','doente':'atestado afastamento','medico':'atestado aso exame','hora extra':'horas extras','extra':'horas extras','almoco':'intervalo intrajornada','ponto':'registro ponto','experiencia':'contrato experiencia','deficiencia':'pcd','deficiente':'pcd','sindicato':'convencao coletiva','lgpd':'dados','assedio':'psicossociais cipa','burnout':'psicossociais','feriado':'feriados'};
function nm(t){return t.normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase()}
function esc(t){return t.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function marca(t,ts){var s=esc(t),n=nm(s);if(!ts.length)return s;var mk=[];ts.forEach(function(w){if(w.length<2)return;var i=0;while((i=n.indexOf(w,i))>-1){mk.push([i,i+w.length]);i+=w.length}});if(!mk.length)return s;mk.sort(function(a,b){return a[0]-b[0]});var o='',p=0;mk.forEach(function(m){if(m[0]<p)return;o+=s.slice(p,m[0])+'<mark>'+s.slice(m[0],m[1])+'</mark>';p=m[1]});return o+s.slice(p)}
function busca(v){var b=nm(v).trim();Object.keys(SIN).forEach(function(k){if((' '+b+' ').indexOf(' '+k+' ')>-1)b+=' '+SIN[k]});var ts=b.split(/[^a-z0-9]+/).filter(function(w){return w.length>1||/\d/.test(w)});if(!ts.length)return[];
return GUIA.map(function(a){var tn=nm(a.t),sc=0,hit=0;ts.forEach(function(w){var h=0;if(tn.indexOf(w)>-1){sc+=6;h=1}if(a.k.indexOf(w)>-1){sc+=3;h=1}if(nm(a.d).indexOf(w)>-1){sc+=2;h=1}if(a.r.indexOf(w)>-1){sc+=1;h=1}hit+=h});if(tn.indexOf(nm(v).trim())>-1)sc+=10;return{a:a,sc:sc*(hit/ts.length)}}).filter(function(x){return x.sc>0}).sort(function(x,y){return y.sc-x.sc}).slice(0,24).map(function(x){x.ts=ts;return x})}
var IC='<svg class="ic" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',SE='<svg class="ic" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
function card(x){var a=x.a,ts=x.ts||[];return '<a class="card" href="guia/'+a.s+'.html"><span class="ct">'+esc(a.c)+(a.n?' <span class="chip nw">Novo</span>':'')+'</span><h3>'+marca(a.t,ts)+'</h3><p>'+marca(a.d,ts)+'</p><span class="mt"><span>'+IC+' '+a.m+' min de leitura</span><b>Ler '+SE+'</b></span></a>'}
var tm;function roda(){var v=q.value;if(!v.trim()){res.classList.remove('on');normal.style.display='';return}var r=busca(v);res.classList.add('on');normal.style.display='none';rt.textContent=r.length?('Resultados para "'+v.trim()+'"'):'Nada encontrado';rs.textContent=r.length?(r.length+(r.length>1?' temas encontrados':' tema encontrado')):'';rl.innerHTML=r.length?r.map(card).join(''):'<div class="vazio">Não achamos esse tema. Tente outra palavra, como <b>férias</b>, <b>rescisão</b> ou <b>escala 5x2</b>, ou veja todos os temas.</div>';try{history.replaceState(null,'','?q='+encodeURIComponent(v.trim()))}catch(e){}}
q.addEventListener('input',function(){clearTimeout(tm);tm=setTimeout(roda,120)});
q.addEventListener('keydown',function(ev){if(ev.key==='Enter'){var f=rl.querySelector('a');if(f)location.href=f.href}if(ev.key==='Escape'){q.value='';roda()}});
document.addEventListener('keydown',function(ev){if(ev.key==='/'&&document.activeElement!==q){ev.preventDefault();q.focus()}});
[].forEach.call(document.querySelectorAll('.pop button'),function(b){b.onclick=function(){q.value=b.getAttribute('data-q');roda();q.focus()}});
var abas=[].slice.call(document.querySelectorAll('.abas button')),cards=[].slice.call(document.querySelectorAll('#grade .card'));
function tema(t){abas.forEach(function(b){b.classList.toggle('on',b.getAttribute('data-tema')===t)});cards.forEach(function(c){c.style.display=!t||c.getAttribute('data-tema')===t?'':'none'})}
abas.forEach(function(b){b.onclick=function(){var t=b.getAttribute('data-tema');tema(t);try{history.replaceState(null,'',t?'?tema='+t:location.pathname)}catch(e){}}});
var P=new URLSearchParams(location.search);if(P.get('tema')){tema(P.get('tema'));var el=document.getElementById('temas');if(el)setTimeout(function(){el.scrollIntoView()},50)}if(P.get('q')){q.value=P.get('q');roda()}
})();
"""

# ---------------------------------------------------------------- imagens de compartilhamento
def imagens():
    from PIL import Image, ImageDraw, ImageFont
    pasta = os.path.join(RAIZ, 'guia', 'img'); os.makedirs(pasta, exist_ok=True)
    fb = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; fr = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
    def fundo():
        im = Image.new('RGB', (1200, 630)); d = ImageDraw.Draw(im)
        for y in range(630):
            t = y / 630; c = (int(10 + (6 - 10) * t), int(42 + (26 - 42) * t), int(114 + (75 - 114) * t)); d.line([(0, y), (1200, y)], fill=c)
        d.ellipse([820, -260, 1460, 380], fill=(18, 64, 150))
        return im, d
    def quebra(d, txt, f, larg):
        ls, cur = [], ''
        for w in txt.split():
            t = (cur + ' ' + w).strip()
            if d.textlength(t, font=f) <= larg: cur = t
            else: ls.append(cur); cur = w
        ls.append(cur); return ls
    def faz(nome, cat, tit, rodape_txt):
        im, d = fundo()
        d.text((70, 62), 'NEXUM RH', font=ImageFont.truetype(fb, 34), fill=(255, 255, 255))
        d.rectangle([272, 66, 274, 100], fill=(54, 163, 255))
        d.text((292, 66), 'Guia trabalhista', font=ImageFont.truetype(fr, 30), fill=(200, 215, 255))
        fc = ImageFont.truetype(fb, 24); w = d.textlength(cat.upper(), font=fc)
        d.rounded_rectangle([70, 150, 70 + w + 36, 196], radius=23, fill=(31, 95, 232)); d.text((88, 158), cat.upper(), font=fc, fill=(255, 255, 255))
        for tam in (66, 60, 54, 48):
            f = ImageFont.truetype(fb, tam); ls = quebra(d, tit, f, 1060)
            if len(ls) <= 4: break
        y = 236
        for l in ls[:4]: d.text((70, y), l, font=f, fill=(255, 255, 255)); y += int(tam * 1.22)
        d.text((70, 560), rodape_txt, font=ImageFont.truetype(fr, 26), fill=(156, 196, 255))
        im.save(os.path.join(pasta, nome + '.png'), optimize=True)
    for a in ART:
        faz(a['slug'], a['cat'], a['titulo'], 'Com o artigo da lei e o link oficial · vendas.nexumdp.com.br')
    faz('guia', 'Atualizado em ' + data_br(HOJE), 'Leis trabalhistas para o comércio, sem juridiquês', 'Escala 5x2, férias, rescisão e mais · vendas.nexumdp.com.br')

# ---------------------------------------------------------------- sitemap
def sitemap():
    p = os.path.join(RAIZ, 'sitemap.xml'); s = open(p, encoding='utf-8').read()
    s = re.sub(r'\s*<url><loc>%s/guia/[^<]+</loc>(<lastmod>[^<]*</lastmod>)?</url>' % re.escape(SITE), '', s)
    s = s.replace('<url><loc>%s/blog.html</loc></url>' % SITE, '<url><loc>%s/blog.html</loc><lastmod>%s</lastmod></url>' % (SITE, HOJE))
    s = re.sub(r'<url><loc>%s/blog.html</loc><lastmod>[^<]*</lastmod></url>' % re.escape(SITE), '<url><loc>%s/blog.html</loc><lastmod>%s</lastmod></url>' % (SITE, HOJE), s)
    novos = ''.join('\n  <url><loc>%s/guia/%s.html</loc><lastmod>%s</lastmod></url>' % (SITE, a['slug'], a['upd']) for a in ART)
    s = s.replace('\n</urlset>', novos + '\n</urlset>').replace('</urlset>\n</urlset>','</urlset>')
    open(p, 'w', encoding='utf-8').write(s)

if __name__ == '__main__':
    os.makedirs(os.path.join(RAIZ, 'guia'), exist_ok=True)
    for a in ART:
        open(os.path.join(RAIZ, 'guia', a['slug'] + '.html'), 'w', encoding='utf-8').write(pagina(a))
    open(os.path.join(RAIZ, 'guia', 'index.html'), 'w', encoding='utf-8').write(
        '<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Guia trabalhista | NEXUM RH</title><link rel="canonical" href="%s/blog.html">'
        '<meta http-equiv="refresh" content="0; url=../blog.html"><meta name="robots" content="noindex"></head><body><a href="../blog.html">Abrir o Guia trabalhista</a></body></html>' % SITE)
    open(os.path.join(RAIZ, 'blog.html'), 'w', encoding='utf-8').write(hub())
    sitemap()
    if '--sem-imagens' not in sys.argv: imagens()
    print('ok:', len(ART), 'artigos')
