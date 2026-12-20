/* Link direto do pedido de seleção terceirizada (20/12/2026): vendas.nexumdp.com.br/#pedir-selecao
   abre o formulário do pedido. A equipe de RH da NEXUM manda esse link pelo Recrutamento.
   Para voltar como era: apague a linha <script src="selecao-link.js..."> do index.html. */
(function () {
  function abrir() {
    if (location.hash !== '#pedir-selecao') return;
    var d = document.getElementById('std'), s = document.getElementById('selecao');
    if (!d || typeof d.showModal !== 'function') { if (s) s.scrollIntoView(); return; }
    if (s) s.scrollIntoView();
    if (!d.open) { d.showModal(); setTimeout(function () { var e = document.getElementById('st-e'); if (e) e.focus(); }, 50); }
  }
  addEventListener('hashchange', abrir);
  if (document.readyState === 'complete') setTimeout(abrir, 300); else addEventListener('load', function () { setTimeout(abrir, 300); });
})();
