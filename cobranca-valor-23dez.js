/* =====================================================================
   Pedido do site (23/12/2026): confere se a cobrança que o conector do
   Asaas gerou tem o mesmo valor do contrato aceito (total do pedido).
   Se não tiver, avisa a NEXUM em Painel do Dono > Falhas dos clientes >
   Erros de tela, para corrigir os valores em Asaas · cobranças.
   O cliente continua vendo a cobrança como ela foi gerada.
   Voltar: tirar a linha <script src="cobranca-valor-23dez.js"> do index.html.
   ===================================================================== */
(function () {
  if (window.__cobv23 || typeof asaasAcompanhar !== 'function' || typeof total !== 'function') return; window.__cobv23 = 1;
  var real = function (v) { return 'R$ ' + (+v || 0).toFixed(2).replace('.', ','); };
  var _aa = asaasAcompanhar;
  asaasAcompanhar = function () {
    try {
      var a = CK.asaas, esperado = total();
      if (a && !a.pago && isFinite(+a.valor) && esperado > 0 && Math.abs(+a.valor - esperado) > 0.009 && !CK.__cobv23) {
        CK.__cobv23 = 1;
        var msg = 'Cobrança do pedido ' + CK.num + ' saiu com ' + real(a.valor) + ', mas o contrato aceito é de ' + real(esperado) + ' (' + CK.plano + ', ' + CK.meses + (CK.meses > 1 ? ' meses' : ' mês') + '). Confira os valores em Asaas · cobranças.';
        window.__cobv23msg = msg;
        if (window.NX_ASAAS) fetch(window.NX_ASAAS + '/api/erro-tela', { method: 'POST', keepalive: true, headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ sistema: 'Site', tela: 'Pedido do site', empresa: (CK.d && CK.d.nome) || '', msg: msg, stack: '', url: location.pathname, aparelho: navigator.userAgent }) }).catch(function () { });
      }
    } catch (e) { }
    return _aa.apply(this, arguments);
  };
})();
