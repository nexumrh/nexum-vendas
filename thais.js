/* =====================================================================
   Thaís, assistente da NEXUM no site (20/12/2026)
   - Menu com as opções: cadastrar a empresa (teste grátis de 7 dias), planos e preços,
     pedir colaborador (Recrutamento e Seleção), demonstração, fidelidade e cancelamento,
     já sou cliente, ver o sistema por dentro e falar com um consultor.
   - O cadastro é feito na conversa: a Thaís pergunta os dados e abre o "Crie sua conta"
     do NEXUM RH já preenchido. A pessoa só cria a senha e aceita os termos lá.
   - Antes de chamar o consultor, a Thaís oferece resolver. No segundo pedido, chama a equipe.
   Para desligar: tirar a linha <script src="thais.js"> do index.html.
   ===================================================================== */
(function () {
  'use strict';
  var APP_RH = 'https://rh.nexumdp.com.br/', PAY = 'https://pay.nexumdp.com.br/';
  var FS = 'https://firestore.googleapis.com/v1/projects/nexum-30044/databases/(default)/documents/', KEYF = 'AIzaSyDdcLJdO2qnmiGsR1EsKFu-uJfs4FRNvA4';
  var PL = { essencial: ['Ponto Essencial', 189, 149, 'até 10 funcionários, só o ponto, banco de horas, atestados, chat e holerite'], profissional: ['Profissional', 349, 299, 'até 50 funcionários, com todos os recursos'], empresa: ['Empresarial', 589, 539, 'funcionários ilimitados, com todos os recursos'] };
  var T = { etapa: null, cad: {}, pediuConsultor: 0, widget: 'menu' };
  var es = function (t) { return String(t == null ? '' : t).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
  var brl = function (v) { return 'R$ ' + Number(v).toLocaleString('pt-BR', { minimumFractionDigits: 0, maximumFractionDigits: 2 }); };
  var ic = function (d) { return '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + d + '</svg>'; };
  var I = {
    cad: ic('<path d="M3 21h18"/><path d="M5 21V7l7-4 7 4v14"/><path d="M9 21v-6h6v6"/><path d="M9 10h.01M15 10h.01"/>'),
    preco: ic('<path d="M20.6 13.4 13.4 20.6a2 2 0 0 1-2.8 0L3 13V3h10l7.6 7.6a2 2 0 0 1 0 2.8z"/><circle cx="7.5" cy="7.5" r="1.5"/>'),
    pessoa: ic('<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M19 8v6M16 11h6"/>'),
    agenda: ic('<rect x="3" y="4.5" width="18" height="16" rx="2"/><path d="M3 9.5h18M8 2.5v4M16 2.5v4"/><path d="m9 15 2 2 4-4"/>'),
    contrato: ic('<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 13h8M8 17h5"/>'),
    cliente: ic('<path d="M12 3 4 6v6c0 5 3.5 8.5 8 9 4.5-.5 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>'),
    olho: ic('<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>'),
    fone: ic('<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>'),
    menu: ic('<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>'),
    ok: ic('<path d="M20 6 9 17l-5-5"/>'),
    up: ic('<path d="M7 10v11"/><path d="M15 5.9 14 10h5.8a2 2 0 0 1 2 2.3l-1.4 7A2 2 0 0 1 18.4 21H7V10l4.3-7.6A1.9 1.9 0 0 1 15 5.9z"/>'),
    down: ic('<path d="M17 14V3"/><path d="M9 18.1 10 14H4.2a2 2 0 0 1-2-2.3l1.4-7A2 2 0 0 1 5.6 3H17v11l-4.3 7.6A1.9 1.9 0 0 1 9 18.1z"/>')
  };
  var MENU = [
    ['cadastrar', 'Cadastrar minha empresa', 'Teste grátis de 7 dias', I.cad],
    ['planos', 'Planos e preços', 'Com e sem fidelidade', I.preco],
    ['colaborador', 'Pedir colaborador', 'Recrutamento e Seleção', I.pessoa],
    ['demo', 'Agendar demonstração', 'Pelo Google Meet', I.agenda],
    ['fidelidade', 'Fidelidade e cancelamento', 'Como funciona o contrato', I.contrato],
    ['cliente', 'Já sou cliente', 'Entrar, suporte e pagamento', I.cliente],
    ['ver', 'Ver o sistema por dentro', 'Sem cadastro', I.olho],
    ['consultor', 'Falar com um consultor', 'Pessoa da equipe', I.fone]
  ];
  var CSS = '.th-av{width:34px;height:34px;flex:0 0 34px;border-radius:50%;background:linear-gradient(135deg,#3F7BFF,#1A3FA8);display:grid;place-items:center;font-weight:800;font-size:15px;color:#fff;box-shadow:0 0 0 2px rgba(255,255,255,.35)}'
    + '.sv-p header .th-av+div{min-width:0}'
    + '.th-menu{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:2px 0 4px}'
    + '.th-op{display:flex;align-items:flex-start;gap:9px;text-align:left;border:1px solid #D9E2F5;background:#fff;border-radius:14px;padding:10px;cursor:pointer;font:inherit;color:#0E1A4A;transition:border-color .15s,box-shadow .15s,transform .15s}'
    + '.th-op:hover{border-color:#1F5FE8;box-shadow:0 6px 16px rgba(31,95,232,.12);transform:translateY(-1px)}.th-op:focus-visible{outline:3px solid #9DBBFF;outline-offset:2px}'
    + '.th-op i{flex:0 0 30px;height:30px;border-radius:9px;background:#EEF4FF;color:#1F5FE8;display:grid;place-items:center;font-style:normal}'
    + '.th-op b{display:block;font-size:13.5px;line-height:1.25}.th-op small{display:block;font-size:11.5px;color:#5B6782;margin-top:2px;line-height:1.3}'
    + '.th-op.c i{background:#F1F3F8;color:#4B5563}'
    + '.th-ch{display:flex;flex-wrap:wrap;gap:6px;margin:2px 0}.th-ch button,.th-ch a{border:1.5px solid #CFDDFF;background:#fff;color:#1F4FC7;border-radius:999px;padding:7px 12px;font:inherit;font-size:13px;font-weight:600;cursor:pointer;text-decoration:none;display:inline-flex;align-items:center;gap:6px}'
    + '.th-ch button:hover,.th-ch a:hover{background:#EEF4FF}.th-ch .pri{background:#1F5FE8;border-color:#1F5FE8;color:#fff}.th-ch .pri:hover{background:#1749BD}'
    + '.th-card{background:#fff;border:1px solid #D9E2F5;border-radius:14px;padding:12px 14px;font-size:13.5px;color:#17213A}'
    + '.th-card h4{margin:0 0 8px;font-size:14px;color:#0E1A4A;display:flex;align-items:center;gap:6px}.th-card dl{display:grid;grid-template-columns:auto 1fr;gap:4px 10px;margin:0 0 10px}.th-card dt{color:#5B6782}.th-card dd{margin:0;font-weight:600;word-break:break-word}'
    + '.th-pl{border-radius:12px;background:#EEF4FF;border:1px solid #CFDDFF;padding:9px 11px;margin:0 0 10px;line-height:1.45}.th-pl b{color:#1F4FC7}'
    + '.th-card label{display:flex;gap:8px;align-items:flex-start;font-size:12.5px;color:#4B5563;margin:0 0 10px}.th-card label input{margin-top:2px}'
    + '.th-tab{width:100%;border-collapse:collapse;font-size:13px;margin:0 0 8px}.th-tab td{padding:6px 0;border-bottom:1px solid #EEF1F6}.th-tab td+td{text-align:right;white-space:nowrap}.th-tab small{display:block;color:#5B6782;font-size:11.5px}'
    + '.th-step{font-size:11.5px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:#1F5FE8;margin:0 0 2px}'
    + '.sv-s.th-s{gap:6px}.sv-s.th-s>button:not(.th-x){display:none!important}.th-x{flex:0 0 auto;display:inline-flex;align-items:center;gap:6px;border:1.5px solid #D5DDEE;background:#fff;color:#0A2A72;border-radius:999px;padding:7px 12px;font:inherit;font-size:13px;font-weight:600;cursor:pointer;white-space:nowrap}.th-x:hover{background:#EEF4FF}.th-x.pri{background:#0A2A72;border-color:#0A2A72;color:#fff}'
    + '.th-aj{background:#F5F8FF;border:1px solid #D5E0FA;border-radius:12px;padding:10px 12px;margin:2px 0}.th-aj b{display:block;font-size:13.5px;color:#0E1A4A;margin:0 0 8px;text-align:center}.th-aj .th-ch{justify-content:center}.th-aj .th-ch button{display:inline-flex;align-items:center;gap:6px}.th-aj .th-ch svg{width:16px;height:16px}'
    + '@media(max-width:420px){.th-menu{grid-template-columns:1fr}}';

  function SV() { return window.__sv; }
  function vivo() { return !!(window.__cv && window.__cv.vivo); }
  function diz(t) { var s = SV(); if (!s) return; s.msgs.push({ role: 'assistant', content: t }); }
  function ouve(t) { var s = SV(); if (!s) return; s.msgs.push({ role: 'user', content: t }); }
  function pinta() { var s = SV(); if (s && s.pinta) s.pinta(); }
  function painelAberto() { var p = document.getElementById('sv-p'); return p && !p.hidden; }
  function abrirPainel() { if (!painelAberto()) { var b = document.getElementById('sv-b'); if (b) b.click(); } }

  /* ---------- o que aparece embaixo da última mensagem ---------- */
  function menuHtml() { return '<div class="th-menu" role="group" aria-label="O que a Thaís pode fazer">' + MENU.map(function (m) { return '<button type="button" class="th-op' + (m[0] === 'consultor' ? ' c' : '') + '" data-th="' + m[0] + '"><i>' + m[3] + '</i><span><b>' + es(m[1]) + '</b><small>' + es(m[2]) + '</small></span></button>'; }).join('') + '</div>'; }
  function chips(l) { return '<div class="th-ch">' + l.map(function (x) { return x.href ? '<a href="' + es(x.href) + '"' + (x.novo ? ' target="_blank" rel="noopener"' : '') + (x.pri ? ' class="pri"' : '') + '>' + es(x.t) + '</a>' : '<button type="button" data-th="' + es(x.a) + '"' + (x.pri ? ' class="pri"' : '') + '>' + es(x.t) + '</button>'; }).join('') + '</div>'; }
  var W = {
    menu: function () { return menuHtml(); },
    voltar: function () { return chips([{ a: 'menu', t: 'Ver o menu' }]); },
    planos: function () { return chips([{ a: 'cadastrar', t: 'Cadastrar minha empresa', pri: 1 }, { a: 'ir-planos', t: 'Ver os planos no site' }, { a: 'fidelidade', t: 'Como é a fidelidade' }, { a: 'menu', t: 'Menu' }]); },
    fidelidade: function () { return chips([{ a: 'cadastrar', t: 'Testar grátis por 7 dias', pri: 1 }, { href: 'contrato.html#c22', t: 'Ler o contrato', novo: 1 }, { a: 'menu', t: 'Menu' }]); },
    colaborador: function () { return chips([{ a: 'pedir-selecao', t: 'Pedir candidatos à NEXUM', pri: 1 }, { a: 'ir-recrutamento', t: 'Conhecer o sistema de Recrutamento' }, { a: 'menu', t: 'Menu' }]); },
    demo: function () { return chips([{ href: 'demo.html', t: 'Escolher dia e horário', pri: 1 }, { a: 'ver', t: 'Ver o sistema agora' }, { a: 'menu', t: 'Menu' }]); },
    cliente: function () { return chips([{ href: APP_RH, t: 'Entrar no NEXUM RH', novo: 1, pri: 1 }, { href: APP_RH + 'nexum_portal.html', t: 'Portal do Colaborador', novo: 1 }, { href: PAY, t: 'Pagar ou ver fatura (NEXUM PAY)', novo: 1 }, { a: 'menu', t: 'Menu' }]); },
    ver: function () { return chips([{ href: APP_RH + '#demo', t: 'Abrir a demonstração', novo: 1, pri: 1 }, { a: 'cadastrar', t: 'Cadastrar minha empresa' }, { a: 'menu', t: 'Menu' }]); },
    consultor: function () { return menuHtml() + chips([{ a: 'consultor-mesmo', t: 'Quero mesmo falar com uma pessoa' }]); },
    pular: function () { return chips([{ a: 'pular', t: 'Pular' }, { a: 'cancelar-cad', t: 'Cancelar o cadastro' }]); },
    passo: function () { return chips([{ a: 'cancelar-cad', t: 'Cancelar o cadastro' }]); },
    tamanho: function () { return chips([{ a: 'tam:essencial', t: 'Até 10' }, { a: 'tam:profissional', t: '11 a 50' }, { a: 'tam:empresa', t: 'Mais de 50' }]); },
    resumo: resumoHtml,
    /* 30/12: depois de uma resposta da IA, só "Essa resposta ajudou?"; o menu aparece no "Não ajudou" */
    ajudou: function () { return '<div class="th-aj" role="group" aria-label="Avaliar a resposta"><b>Essa resposta ajudou?</b><div class="th-ch"><button type="button" data-th="aj-sim">' + I.up + 'Ajudou</button><button type="button" data-th="aj-nao">' + I.down + 'Não ajudou</button></div></div>'; },
    pronto: function () { return chips([{ href: linkCadastro(), t: 'Abrir o cadastro de novo', novo: 1, pri: 1 }, { a: 'menu', t: 'Menu' }]); },
    nada: function () { return ''; }
  };
  window.__thaisDepois = function (c) {
    var inp = document.getElementById('sv-t'); if (inp && !vivo()) inp.placeholder = T.etapa ? 'Escreva aqui a resposta' : 'Escreva sua pergunta';
    if (!c || vivo()) return;
    var s = SV();
    if (s && s.enviando) { T.esperaIA = true; return; } // esperando a resposta: nada embaixo dos três pontinhos
    if (T.esperaIA && s) {
      T.esperaIA = false;
      var u = s.msgs[s.msgs.length - 1];
      if (u && u.role === 'assistant' && !s.form && !T.etapa) {
        T.widget = 'ajudou';
        // a conversa para no começo da resposta nova, e não no fim
        var n = s.msgs.length - 1;
        Promise.resolve().then(function () { var el = c.children[n]; if (el) c.scrollTop = Math.min(c.scrollHeight, Math.max(0, c.scrollTop + el.getBoundingClientRect().top - c.getBoundingClientRect().top - 8)); });
      }
    }
    var f = W[T.widget] || W.nada, h = f(); if (!h) return;
    var d = document.createElement('div'); d.className = 'th-w'; d.innerHTML = h; c.appendChild(d);
  };

  /* ---------- cadastro na conversa ---------- */
  var PASSOS = [
    ['emp', 'Qual é o nome da empresa?', 'passo'],
    ['cnpj', 'Qual é o CNPJ da empresa? Se preferir, toque em Pular e você coloca depois.', 'pular'],
    ['nome', 'E o seu nome completo?', 'passo'],
    ['email', 'Qual e-mail você vai usar para entrar no sistema?', 'passo'],
    ['tel', 'Qual é o seu WhatsApp com DDD?', 'passo'],
    ['tam', 'Quantos funcionários a empresa tem?', 'tamanho']
  ];
  function perguntar() {
    var i = PASSOS.findIndex(function (p) { return p[0] === T.etapa; }), p = PASSOS[i];
    diz(p[1]); T.widget = p[2]; pinta(); foco();
  }
  function proximo() {
    var i = PASSOS.findIndex(function (p) { return p[0] === T.etapa; });
    if (i < PASSOS.length - 1) { T.etapa = PASSOS[i + 1][0]; perguntar(); return; }
    T.etapa = null; diz('Pronto! Confira os dados. Se estiver tudo certo, eu abro o cadastro do NEXUM RH já preenchido e você só cria a sua senha.'); T.widget = 'resumo'; pinta();
  }
  function validar(k, v) {
    v = String(v || '').trim();
    if (k === 'emp') return v.length >= 2 ? [v.slice(0, 160)] : [null, 'Me diga o nome da empresa, com pelo menos 2 letras.'];
    if (k === 'cnpj') { var d = v.replace(/\D/g, ''); return d.length === 14 ? [d.replace(/^(\d{2})(\d{3})(\d{3})(\d{4})(\d{2})$/, '$1.$2.$3/$4-$5')] : [null, 'O CNPJ tem 14 números. Confira ou toque em Pular.']; }
    if (k === 'nome') return v.length >= 3 && /\s/.test(v) ? [v.slice(0, 120)] : [null, 'Me diga o seu nome e sobrenome.'];
    if (k === 'email') return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v) ? [v.toLowerCase().slice(0, 160)] : [null, 'Esse e-mail não parece completo. Confira e escreva de novo.'];
    if (k === 'tel') { var t = v.replace(/\D/g, '').replace(/^55(?=\d{10,11}$)/, ''); return t.length === 10 || t.length === 11 ? [t] : [null, 'Escreva o WhatsApp com DDD, por exemplo 45 99999-9999.']; }
    return [v];
  }
  function responder(texto) {
    var k = T.etapa, r = validar(k, texto); ouve(texto);
    if (r[0] == null) { diz(r[1]); pinta(); foco(); return; }
    T.cad[k] = r[0]; proximo();
  }
  function iniciarCadastro() {
    T.cad = {}; T.etapa = 'emp';
    diz('Vamos lá! Em 1 minuto eu cadastro a sua empresa para o **teste grátis de 7 dias**, com todos os recursos e sem cartão. Você pode cancelar o cadastro quando quiser.');
    perguntar();
  }
  function linkCadastro() {
    var c = T.cad, q = new URLSearchParams();
    if (c.emp) q.set('emp', c.emp); if (c.cnpj) q.set('cnpj', c.cnpj); if (c.nome) q.set('nome', c.nome); if (c.email) q.set('email', c.email); if (c.tel) q.set('tel', c.tel); if (c.tam) q.set('plano', c.tam);
    q.set('origem', 'thais'); return APP_RH + '?' + q.toString() + '#criar';
  }
  function resumoHtml() {
    var c = T.cad, p = PL[c.tam] || PL.profissional, fone = (c.tel || '').replace(/^(\d{2})(\d{4,5})(\d{4})$/, '($1) $2-$3');
    return '<div class="th-card"><h4>' + I.ok + ' Seu cadastro</h4><dl><dt>Empresa</dt><dd>' + es(c.emp) + '</dd>' + (c.cnpj ? '<dt>CNPJ</dt><dd>' + es(c.cnpj) + '</dd>' : '') + '<dt>Nome</dt><dd>' + es(c.nome) + '</dd><dt>E-mail</dt><dd>' + es(c.email) + '</dd><dt>WhatsApp</dt><dd>' + es(fone) + '</dd></dl>'
      + '<div class="th-pl">Plano indicado: <b>' + es(p[0]) + '</b> (' + es(p[3]) + '). Depois dos 7 dias grátis: <b>' + brl(p[1]) + '/mês</b>, ou <b>' + brl(p[2]) + '/mês</b> no Plano Fidelidade de 12 meses.</div>'
      + '<label><input type="checkbox" id="th-ok" checked> Autorizo a NEXUM a usar estes dados para criar a conta e a falar comigo sobre o sistema por aqui e pelo WhatsApp.</label>'
      + chips([{ a: 'criar', t: 'Criar minha conta agora', pri: 1 }, { a: 'corrigir', t: 'Corrigir os dados' }, { a: 'cancelar-cad', t: 'Cancelar' }]) + '</div>';
  }
  function salvarLead() {
    var c = T.cad, p = PL[c.tam] || PL.profissional, S = function (v) { return { stringValue: String(v) }; };
    var resumo = ('Cadastro pela Thaís para o teste grátis. E-mail: ' + c.email + (c.cnpj ? ' · CNPJ: ' + c.cnpj : '') + ' · Plano indicado: ' + p[0]).slice(0, 480);
    var conv = (SV().msgs || []).slice(-30).map(function (m) { return { mapValue: { fields: { r: S(m.role === 'user' ? 'u' : 'b'), t: S(String(m.content).slice(0, 900)) } } }; });
    var corpo = { fields: { nome: S(c.nome), whatsapp: S(c.tel), empresa: S(c.emp), funcionarios: S({ essencial: 'até 10', profissional: '11 a 50', empresa: 'mais de 50' }[c.tam] || ''), resumo: S(window.NX_CANAL27_RES ? NX_CANAL27_RES(resumo, 495) : resumo), plano: S(p[0]), status: S('novo'), origem: S('Thaís: cadastro do teste grátis'), em: S(new Date().toISOString()), conversa: { arrayValue: { values: conv } } } };
    try { var ind = typeof INDIC === 'function' ? INDIC() : ''; if (ind) corpo.fields.indicadoPor = S(String(ind).slice(0, 59)); } catch (e) { }
    return (typeof gravarLead === 'function' ? gravarLead(FS + 'leads?key=' + KEYF, corpo) : fetch(FS + 'leads?key=' + KEYF, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(corpo) })).then(function (r) { return r.ok; }).catch(function () { return false; });
  }
  function criar() {
    var ok = document.getElementById('th-ok');
    if (ok && !ok.checked) { diz('Para eu criar a conta, preciso que você autorize o uso dos dados. Marque a caixinha e toque de novo em Criar minha conta agora.'); pinta(); return; }
    var url = linkCadastro(); window.open(url, '_blank', 'noopener');
    ouve('Criar minha conta agora');
    diz('Abri o cadastro do NEXUM RH em outra aba, já preenchido com os seus dados. Lá você só **cria a sua senha** e **aceita os termos**. Pronto: o teste grátis de 7 dias começa na hora. Se a aba não abriu, toque no botão abaixo.');
    T.widget = 'pronto'; pinta(); salvarLead();
    try { if (typeof gtag === 'function') gtag('event', 'generate_lead', { origem: 'thais' }); } catch (e) { }
  }

  /* ---------- respostas do menu ---------- */
  var R = {
    planos: function () {
      diz('Estes são os planos do NEXUM RH, por mês. Todos têm **7 dias grátis**, sem cartão:\n- **Ponto Essencial** (até 10 funcionários, só o ponto): R$ 189, ou **R$ 149** no Plano Fidelidade de 12 meses\n- **Profissional** (até 50, com tudo): R$ 349, ou **R$ 299** com fidelidade\n- **Empresarial** (ilimitado, com tudo): R$ 589, ou **R$ 539** com fidelidade\nO Recrutamento e Seleção é à parte, por R$ 289 por mês. Quantos funcionários a sua empresa tem? Eu já te indico o plano.');
      T.widget = 'planos';
    },
    fidelidade: function () {
      diz('Funciona assim:\n- Nos **7 dias de teste grátis** você desiste sem custo nenhum.\n- Depois do teste, o contrato é de **12 meses de fidelidade**. Cancelar antes do fim gera multa das mensalidades que faltam, como está no contrato.\n- Em até 7 dias do primeiro pagamento, você ainda pode se arrepender e recebe o valor de volta.\n- No Plano Fidelidade a mensalidade fica menor: R$ 149, R$ 299 ou R$ 539, conforme o plano.\n- Os seus dados são seus: você baixa tudo a qualquer momento.');
      T.widget = 'fidelidade';
    },
    colaborador: function () {
      diz('Posso pedir colaboradores para a sua empresa de dois jeitos:\n- **Seleção feita pela NEXUM**: a nossa equipe de RH divulga a vaga, faz a triagem e as entrevistas e te apresenta os candidatos. R$ 200 por candidato apresentado e R$ 400 por candidato contratado, sem mensalidade.\n- **Sistema de Recrutamento e Seleção**: você mesmo conduz as vagas, com link de candidatura, testes e entrevistas por vídeo, por R$ 289 por mês.\nQuer que eu abra o pedido de candidatos agora?');
      T.widget = 'colaborador';
    },
    demo: function () { diz('Uma pessoa da NEXUM mostra o sistema ao vivo pelo Google Meet, com o caso da sua empresa, sem compromisso. Você escolhe o dia e o horário que preferir. Se quiser ver agora, sem esperar, abra a demonstração com dados de exemplo.'); T.widget = 'demo'; },
    cliente: function () { diz('Que bom ter você com a gente! Por aqui você entra no sistema, abre o Portal do Colaborador ou paga e vê as faturas no NEXUM PAY. Dentro do NEXUM RH, a OLIVIA e o suporte pelo chat ajudam com qualquer dúvida do sistema.'); T.widget = 'cliente'; },
    ver: function () { diz('Dá para ver o NEXUM RH por dentro agora mesmo, com dados de exemplo e sem cadastro. Mexa à vontade: nada do que você fizer fica salvo.'); T.widget = 'ver'; }
  };
  function acao(a, rot) {
    if (!a) return;
    if (a === 'aj-sim') { ouve('Ajudou'); diz('Que bom! Se tiver outra dúvida, é só escrever.'); T.widget = 'nada'; pinta(); return; }
    if (a === 'aj-nao') { ouve('Não ajudou'); diz('Poxa, desculpe! Escolha uma opção abaixo ou escreva a sua dúvida de outro jeito.'); T.widget = 'menu'; pinta(); return; }
    if (a === 'menu') { ouve('Ver o menu'); diz('Claro! O que você precisa?'); T.widget = 'menu'; pinta(); return; }
    if (a === 'cadastrar') { if (rot) ouve(rot); iniciarCadastro(); return; }
    if (a === 'pular' && T.etapa === 'cnpj') { ouve('Pular'); proximo(); return; }
    if (a.indexOf('tam:') === 0 && T.etapa === 'tam') { var k = a.slice(4); ouve({ essencial: 'Até 10', profissional: '11 a 50', empresa: 'Mais de 50' }[k]); T.cad.tam = k; proximo(); return; }
    if (a === 'cancelar-cad') { T.etapa = null; ouve('Cancelar o cadastro'); diz('Tudo bem, cancelei. Quando quiser, é só tocar em Cadastrar minha empresa. Posso ajudar com outra coisa?'); T.widget = 'menu'; pinta(); return; }
    if (a === 'corrigir') { ouve('Corrigir os dados'); diz('Sem problema, vamos de novo, um dado por vez.'); T.etapa = 'emp'; perguntar(); return; }
    if (a === 'criar') { criar(); return; }
    if (a === 'ir-planos') { var pl = document.getElementById('planos'); if (pl) pl.scrollIntoView({ behavior: 'smooth' }); return; }
    if (a === 'ir-recrutamento') { var rs = document.getElementById('recrutamento'); if (rs) rs.scrollIntoView({ behavior: 'smooth' }); return; }
    if (a === 'pedir-selecao') { var b = document.querySelector('[data-st]'); if (b) b.click(); else location.hash = 'pedir-selecao'; return; }
    if (a === 'consultor') { consultor(rot || 'Falar com um consultor'); return; }
    if (a === 'consultor-mesmo') { ouve('Quero mesmo falar com uma pessoa'); pinta(); chamarEquipe(); return; }
    if (R[a]) { T.etapa = null; if (rot) ouve(rot); R[a](); pinta(); }
  }
  function consultor(rot) {
    T.pediuConsultor++;
    if (T.pediuConsultor >= 2) { ouve(rot); pinta(); chamarEquipe(); return; }
    ouve(rot);
    diz('Antes de chamar o consultor, deixa eu tentar resolver agora. Eu cadastro a sua empresa para o teste grátis, mostro os preços, agendo a demonstração ou abro o pedido de colaboradores, tudo por aqui. O que você precisa? Se preferir mesmo uma pessoa, é só tocar no botão de baixo.');
    T.widget = 'consultor'; pinta();
  }
  function chamarEquipe() {
    T.widget = 'nada';
    var orig = document.querySelector('.sv-s [data-sv*="consultor"]');
    if (orig) { orig.click(); return; }
    var pes = document.getElementById('cv-pes'); if (pes) { T.liberado = true; pes.click(); }
  }
  function foco() { setTimeout(function () { var i = document.getElementById('sv-t'); if (i && painelAberto()) { i.focus(); i.placeholder = T.etapa ? 'Escreva aqui a resposta' : 'Escreva sua pergunta'; } }, 60); }

  /* ---------- liga no chat que já existe ---------- */
  function montar() {
    var p = document.getElementById('sv-p'), s = p && p.querySelector('.sv-s'); if (!p || !s || p.dataset.thais) return !!(p && p.dataset.thais);
    p.dataset.thais = '1';
    var st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);
    var h = p.querySelector('header'); if (h && !h.querySelector('.th-av')) h.insertAdjacentHTML('afterbegin', '<span class="th-av" aria-hidden="true">T</span>');
    s.classList.add('th-s');
    s.insertAdjacentHTML('afterbegin', [['menu', 'Menu', I.menu, 1], ['cadastrar', 'Cadastrar empresa', I.cad], ['planos', 'Planos', I.preco], ['colaborador', 'Pedir colaborador', I.pessoa], ['consultor', 'Consultor', I.fone]].map(function (x) { return '<button type="button" class="th-x' + (x[3] ? ' pri' : '') + '" data-thx="' + x[0] + '">' + x[2] + es(x[1]) + '</button>'; }).join(''));
    s.addEventListener('click', function (e) { var b = e.target.closest('[data-thx]'); if (!b) return; var a = b.dataset.thx; if (a === 'menu') acao('menu'); else if (a === 'consultor') acao('consultor', 'Falar com um consultor'); else acao(a, b.textContent.trim()); });
    var c = document.getElementById('sv-c');
    c.addEventListener('click', function (e) { var b = e.target.closest('button[data-th]'); if (!b || !c.contains(b)) return; e.preventDefault(); var a = b.dataset.th, item = MENU.filter(function (m) { return m[0] === a; })[0]; acao(a, item ? item[1] : b.textContent.trim()); });
    /* respostas do cadastro vêm pela caixa de texto */
    document.addEventListener('submit', function (e) {
      if (e.target && e.target.id === 'sv-in' && T.etapa && !vivo()) {
        e.preventDefault(); e.stopPropagation(); if (e.stopImmediatePropagation) e.stopImmediatePropagation();
        var i = document.getElementById('sv-t'), t = i.value.trim(); if (!t) return; i.value = ''; responder(t);
      }
      else if (e.target && e.target.id === 'sv-in' && !vivo()) T.widget = 'voltar';
    }, true);
    /* "Falar com uma pessoa": a Thaís oferece resolver uma vez antes */
    p.addEventListener('click', function (e) {
      var b = e.target.closest('#cv-pes'); if (!b || vivo() || T.liberado || (window.__cv && window.__cv.sess)) return;
      if (T.pediuConsultor >= 1) { T.liberado = true; return; }
      e.preventDefault(); e.stopPropagation(); if (e.stopImmediatePropagation) e.stopImmediatePropagation();
      consultor('Falar com uma pessoa');
    }, true);
    var sv = SV(); if (sv && sv.msgs.length) pinta();
    return true;
  }
  /* espera o chat existir */
  var n = 0; (function tenta() { if (montar() || ++n > 80) return; setTimeout(tenta, 150); })();
  window.__thais = { T: T, acao: acao, abrir: function (a) { abrirPainel(); setTimeout(function () { acao(a || 'menu'); }, 120); } };
  /* ?thais=cadastrar abre o chat direto no cadastro */
  try { var q = new URLSearchParams(location.search).get('thais'); if (q) addEventListener('load', function () { setTimeout(function () { abrirPainel(); if (q !== 'menu') setTimeout(function () { acao(q, (MENU.filter(function (m) { return m[0] === q; })[0] || [])[1]); }, 200); }, 600); }); } catch (e) { }
})();
