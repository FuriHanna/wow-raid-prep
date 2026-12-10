(function () {
  var ROLLEN = { tank: 'Tank', heil: 'Heiler', nah: 'Nahkampf', fern: 'Fernkampf' };
  var KLASSEN = {
    krieger: 'Krieger', paladin: 'Paladin', jaeger: 'Jäger', schurke: 'Schurke', priester: 'Priester',
    schamane: 'Schamane', magier: 'Magier', hexer: 'Hexenmeister', druide: 'Druide'
  };
  var stand = { rolle: '', klasse: '' };

  function lesen() {
    try {
      stand.rolle = localStorage.getItem('hyjal-rolle') || '';
      stand.klasse = localStorage.getItem('hyjal-klasse') || '';
    } catch (e) {}
    var p = new URLSearchParams(location.search);
    if (p.has('rolle')) stand.rolle = p.get('rolle');
    if (p.has('klasse')) stand.klasse = p.get('klasse');
    if (!ROLLEN[stand.rolle]) stand.rolle = '';
    if (!KLASSEN[stand.klasse]) stand.klasse = '';
  }

  function zeigen() {
    var b = document.body;
    if (stand.rolle) b.setAttribute('data-rolle', stand.rolle); else b.removeAttribute('data-rolle');
    if (stand.klasse) b.setAttribute('data-klasse', stand.klasse); else b.removeAttribute('data-klasse');
    document.querySelectorAll('.wahl button[data-rolle]').forEach(function (k) {
      k.setAttribute('aria-pressed', String(k.dataset.rolle === stand.rolle));
    });
    document.querySelectorAll('.wahl button[data-klasse]').forEach(function (k) {
      k.setAttribute('aria-pressed', String(k.dataset.klasse === stand.klasse));
    });
    document.querySelectorAll('details.ktipp').forEach(function (d) { d.open = !!stand.klasse; });
    document.querySelectorAll('details.kkarte').forEach(function (d) {
      d.open = d.dataset.k === stand.klasse;
      d.style.order = d.dataset.k === stand.klasse ? '-1' : '';
    });
    var du = document.getElementById('du-text');
    if (du) {
      var teile = [];
      if (stand.klasse) teile.push(KLASSEN[stand.klasse]);
      if (stand.rolle) teile.push(ROLLEN[stand.rolle]);
      du.innerHTML = teile.length
        ? 'Du siehst: <b>' + teile.join(' · ') + '</b>'
        : 'Du siehst: <b>alle Rollen</b>';
    }
    try {
      localStorage.setItem('hyjal-rolle', stand.rolle);
      localStorage.setItem('hyjal-klasse', stand.klasse);
    } catch (e) {}
  }

  document.addEventListener('click', function (ev) {
    var k = ev.target.closest('.wahl button');
    if (!k) return;
    if ('rolle' in k.dataset) stand.rolle = k.dataset.rolle === stand.rolle ? '' : k.dataset.rolle;
    if ('klasse' in k.dataset) stand.klasse = k.dataset.klasse === stand.klasse ? '' : k.dataset.klasse;
    zeigen();
  });

  lesen();
  zeigen();
})();
