/* Canal de origem do visitante (27/12/2026, pedido da Wevellen: "Investimento em anúncios")
   Guarda no aparelho, por 90 dias, por onde a pessoa chegou ao site:
   - link com utm_source (o "Link para o anúncio" do Painel do Dono monta esse link);
   - código do clique do Google (gclid), do TikTok (ttclid) ou do Facebook e Instagram (fbclid);
   - o site de onde veio (busca do Google, Instagram, Facebook...).
   O lead do chat, da demonstração e do diagnóstico leva "Veio por: ..." no resumo, e o cadastro do
   teste grátis leva o campo canal. O Painel do Dono (Anúncios e retorno) cruza com o gasto de cada canal.
   Não guarda nome, telefone nem nada da pessoa: só o canal, a campanha e a data.
   Voltar: tirar a linha <script src="/canal-27dez.js"> das páginas. */
(function () {
  'use strict';
  var K = 'nx:canal27', DIAS = 90;
  var NOMES = { instagram: 'Instagram', facebook: 'Facebook', google: 'Google', tiktok: 'TikTok', youtube: 'YouTube', linkedin: 'LinkedIn', outro: 'outro canal pago', whatsapp: 'WhatsApp', busca: 'busca no Google', site: 'site, acesso direto', outros: 'link de outro site' };
  function ler() { try { var o = JSON.parse(localStorage.getItem(K) || 'null'); if (o && o.c && Date.now() - (+o.em || 0) < DIAS * 864e5) return o; } catch (e) { } return null; }
  function gravar(o) { try { localStorage.setItem(K, JSON.stringify(o)); } catch (e) { } }
  function por(t) { t = String(t || '').toLowerCase();
    if (/insta|^ig$|\big\b/.test(t)) return 'instagram'; if (/facebook|^fb$|\bfb\b|meta/.test(t)) return 'facebook'; if (/tik ?tok/.test(t)) return 'tiktok';
    if (/youtube|youtu\.be/.test(t)) return 'youtube'; if (/linkedin|lnkd/.test(t)) return 'linkedin'; if (/google|adwords|gads/.test(t)) return 'google'; if (/whats|wa\.me/.test(t)) return 'whatsapp'; return ''; }
  try {
    var q = new URLSearchParams(location.search), src = String(q.get('utm_source') || '').slice(0, 40), med = String(q.get('utm_medium') || '').toLowerCase().slice(0, 40), camp = String(q.get('utm_campaign') || '').replace(/[^\w\-. ]+/g, '').slice(0, 60);
    var ref = ''; try { ref = document.referrer ? new URL(document.referrer).hostname.toLowerCase() : ''; } catch (e) { }
    if (ref === location.hostname || /nexumdp\.com\.br$/.test(ref)) ref = '';
    var o = null;
    if (src) { var c = por(src) || 'outro'; o = { c: c, f: src, camp: camp, pago: c !== 'whatsapp' && (/cpc|ppc|paid|pago|anuncio|^ads?$|cpm|social_paid/.test(med) || !!(q.get('gclid') || q.get('ttclid'))) }; }
    else if (q.get('gclid') || q.get('gbraid') || q.get('wbraid')) o = { c: 'google', f: 'gclid', camp: camp, pago: true };
    else if (q.get('ttclid')) o = { c: 'tiktok', f: 'ttclid', camp: camp, pago: true };
    else if (q.get('fbclid')) o = { c: /instagram/.test(ref) ? 'instagram' : 'facebook', f: ref || 'fbclid', camp: camp, pago: false };
    else if (ref) { var p = /(^|\.)(google|bing|yahoo|duckduckgo|ecosia)\./.test(ref) ? 'busca' : por(ref); o = p ? { c: p, f: ref, camp: '', pago: false } : { c: 'outros', f: ref.slice(0, 60), camp: '', pago: false }; }
    else if (!ler()) o = { c: 'site', f: '', camp: '', pago: false };
    /* um link de anúncio novo vale mais que uma visita sem origem; acesso direto não apaga o canal guardado */
    if (o && !(o.c === 'site' && ler())) { o.em = Date.now(); o.pag = String(location.pathname || '/').slice(0, 60); gravar(o); }
  } catch (e) { }
  window.NX_CANAL27 = ler;
  window.NX_CANAL27_TXT = function () { var o = ler(); if (!o) return '';
    return ('Veio por: ' + (NOMES[o.c] || o.c) + (o.c === 'outros' && o.f ? ' (' + o.f + ')' : o.pago ? ' (anúncio' + (o.camp ? ', campanha ' + o.camp : '') + ')' : o.camp ? ' (campanha ' + o.camp + ')' : '')).slice(0, 110); };
  /* acrescenta o canal ao fim do resumo do lead, sem passar do tamanho que o banco aceita */
  window.NX_CANAL27_RES = function (txt, max) { txt = String(txt == null ? '' : txt); max = max || 490; var t = window.NX_CANAL27_TXT(); return t ? txt.slice(0, Math.max(0, max - t.length - 3)) + ' · ' + t : txt.slice(0, max); };
})();
