/* Thaís no site: atendente humano só quando ela não entender ou depois de 3 pedidos (20/12/2026)
   - Some o botão "Falar com uma pessoa" do topo (ele volta como "Voltar à Thaís" durante o atendimento ao vivo),
     o "Consultor" dos atalhos, o "Falar com um consultor" do menu e a sugestão "Quero falar com um consultor".
   - A conversa passa para a equipe quando:
     a) a pessoa escreve "atendente", "consultor" ou "falar com uma pessoa" 3 vezes; ou
     b) a Thaís não entende: a IA marca a resposta com [ATENDENTE], ou a IA não responde e a resposta pronta não sabe o assunto.
   Para voltar ao jeito antigo: tirar a linha <script src="thais-atendente-20dez.js"> do index.html. */
(function () {
  'use strict';
  var VEZES = 3, TAG = /^\s*\[ATENDENTE\]\s*/i;
  var PADRAO = 'Posso te ajudar com planos, ponto pelo celular, folha, holerite e Portal do Colaborador. Se preferir, deixe seu WhatsApp que um consultor te chama.';
  var norm = function (t) { return String(t || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(); };
  var pedido = function (t) {
    var n = norm(t).replace(/[^a-z0-9 ]+/g, ' ').trim();
    if (!n || n.split(/\s+/).length > 8) return false;
    return /\b(atendente|consultor|consultora)\b/.test(n) || /\bfalar com (uma |um |o |a )?(pessoa|humano|vendedor|vendedora|alguem)\b/.test(n) || /\batendimento humano\b/.test(n);
  };
  var SV = function () { return window.__sv; };
  var TH = function () { return window.__thais; };
  var vivo = function () { return !!(window.__cv && window.__cv.vivo); };
  var pedidos = 0;

  var st = document.createElement('style');
  st.textContent = '.sv-p:not(.th-vivo) #cv-pes{display:none!important}.sv-s [data-sv*="consultor"],.th-x[data-thx="consultor"],.th-op[data-th="consultor"],[data-th="consultor-mesmo"]{display:none!important}';
  document.head.appendChild(st);
  setInterval(function () { var p = document.getElementById('sv-p'); if (p) p.classList.toggle('th-vivo', vivo()); }, 400);

  function chamarEquipe(texto) {
    var s = SV(); if (!s) return;
    s.msgs.push({ role: 'assistant', content: texto || 'Certo, vou te passar para uma pessoa da equipe NEXUM.' });
    var t = TH(); if (t && t.T) { t.T.widget = 'nada'; t.T.liberado = true; }
    s.form = false; if (s.pinta) s.pinta();
    var b = document.getElementById('cv-pes'); if (b) b.click();
  }

  // Pedido de atendente digitado: conta e só chama na 3ª vez.
  window.addEventListener('submit', function (e) {
    if (!e.target || e.target.id !== 'sv-in' || vivo()) return;
    var t = TH(); if (t && t.T && t.T.etapa) return; // durante o cadastro quem responde é a Thaís
    var i = document.getElementById('sv-t'), txt = i ? i.value.trim() : ''; if (!txt || !pedido(txt)) return;
    e.preventDefault(); e.stopPropagation(); if (e.stopImmediatePropagation) e.stopImmediatePropagation();
    i.value = ''; var s = SV(); if (!s) return;
    s.msgs.push({ role: 'user', content: txt }); pedidos++;
    if (pedidos >= VEZES) { pedidos = 0; return chamarEquipe(); }
    s.msgs.push({ role: 'assistant', content: pedidos === 1
      ? 'Eu consigo resolver quase tudo por aqui: cadastro para o teste grátis, planos e preços, demonstração e pedido de colaboradores. Me conte o que você precisa, ou escolha no menu.'
      : 'Ainda quero tentar te ajudar. Escreva a sua dúvida com um pouco mais de detalhe. Se mesmo assim preferir falar com uma pessoa, escreva "atendente" mais uma vez.' });
    if (t && t.T) t.T.widget = 'menu';
    if (s.pinta) s.pinta();
  }, true);

  // Thaís não entendeu: a IA marcou [ATENDENTE] ou veio a resposta pronta de quando nada foi entendido.
  var antes = window.__thaisDepois;
  window.__thaisDepois = function (c) {
    var r = antes ? antes.apply(this, arguments) : undefined;
    try {
      var s = SV(); if (!s || vivo()) return r;
      var u = s.msgs[s.msgs.length - 1];
      if (!u || u.role !== 'assistant' || u._at) return r;
      if (TAG.test(u.content) || u.content === PADRAO) {
        u._at = 1;
        var txt = TAG.test(u.content) ? String(u.content).replace(TAG, '').trim() : '';
        if (u.content === PADRAO || !txt) s.msgs.pop(); else u.content = txt;
        setTimeout(function () { chamarEquipe(txt ? 'Vou te passar para uma pessoa da equipe NEXUM.' : 'Não entendi bem a sua pergunta, então vou te passar para uma pessoa da equipe NEXUM.'); }, 0);
      }
    } catch (x) { }
    return r;
  };
})();
