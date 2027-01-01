'use strict';
// Words, links and the cards. The page is whole without this script: Bangla text
// and the links stand in it. What the admin has changed in the app comes on top.
{
  const API = 'https://yyjhgjibdokwqctalgrd.supabase.co/rest/v1/';
  const KEY = 'sb_publishable_qiKQ9Gl4whHJL_S_gStoMA_wRhvwVXu'; // the public key, the same as in the apps
  const $ = i => document.getElementById(i), root = document.documentElement;
  // the pages under en/ are in English for good; their button leads to the same page in Bangla
  const to = $('lang').dataset.to;
  let own = {}, en = !!to;

  // the front page was once the whole site: an old address like /#privacy-place goes on to its page
  const old = document.body.className === 'home' && /^#(privacy|terms|contact)(-\w+)?$/.exec(location.hash);
  if (old) location.replace(`${old[1]}/${location.search}${old[2] ? old[0] : ''}`);

  // ---- language; an address ending in ?lang=en opens in English
  const words = [...document.querySelectorAll('[data-k]')].map(e => ({e, k: e.dataset.k, bn: e.textContent, en: e.dataset.en}));
  const drawn = [['data-90', '৯০ দিন', '90 days'], ['data-13', '১৩+', '13+'], ['data-1x', '১×', '1×']];
  const name = document.querySelector('title'), bnName = name.textContent;
  const all = [...document.querySelectorAll('[data-all]')];
  const cardsOf = b => [...$(b.dataset.all).querySelectorAll('.card')];
  function write() {
    root.lang = en ? 'en' : 'bn';
    for (const w of words) {
      const t = String(own[w.k]?.[en ? 1 : 0] || (en ? w.en : w.bn));
      if (w.e.textContent !== t) w.e.textContent = t; // a heading that is just moving in is left alone
    }
    for (const [a, bn, e] of drawn) for (const x of document.querySelectorAll(`[${a}]`)) x.textContent = en ? e : bn;
    document.title = en ? name.dataset.en : bnName;
    $('lang').textContent = en ? 'বাংলা' : 'English';
    $('lang').lang = en ? 'bn' : 'en';
    buttons();
  }
  function buttons() {
    for (const b of all) {
      const open = cardsOf(b).every(isOpen);
      b.hidden = false;
      b.dataset.open = open ? '1' : '';
      b.textContent = open ? (en ? 'Close all' : 'সব বন্ধ করুন') : (en ? 'Open all' : 'সব একসাথে খুলুন');
    }
  }

  // ---- cards that open and close softly
  const still = () => matchMedia('(prefers-reduced-motion: reduce)').matches && !root.classList.contains('moving');
  const isOpen = d => d.open && !d.classList.contains('shut');
  function turn(d, open, soft = true) {
    if (isOpen(d) === open) return;
    const body = d.querySelector('.body'), from = d.open ? body.offsetHeight : 0;
    body.getAnimations().forEach(a => a.cancel());
    d.classList.toggle('shut', !open);
    if (open) d.open = true;
    const done = () => { if (!open) { d.open = false; d.classList.remove('shut'); } };
    if (!soft || still()) return done();
    body.animate([{height: from + 'px', opacity: open ? 0 : 1}, {height: (open ? body.offsetHeight : 0) + 'px', opacity: open ? 1 : 0}],
      {duration: open ? 420 : 280, easing: 'cubic-bezier(.2,.8,.2,1)'}).onfinish = done;
  }
  for (const d of document.querySelectorAll('details.card')) d.querySelector('summary').onclick = e => {
    e.preventDefault();
    turn(d, !isOpen(d));
    buttons();
  };
  for (const b of all) b.onclick = () => {
    const open = !b.dataset.open;
    for (const d of cardsOf(b)) turn(d, open, false);
    buttons();
  };
  // an address like #privacy-place opens that card
  function go(e) {
    const d = /^#[\w-]+$/.test(location.hash) && document.querySelector(location.hash);
    if (d && d.classList.contains('card')) {
      turn(d, true, false);
      buttons();
      d.scrollIntoView({block: 'center', behavior: e ? 'auto' : 'instant'});
    }
  }
  addEventListener('hashchange', go);

  // ---- links
  const kinds = {
    telegram: ['#29a9eb', '<path d="M21 4L3 11.500l6 2.200L18 7l-7 8 .5 5 3-3.500 4 3z"/>'], facebook: ['#1877f2', 'f'], instagram: ['#e1306c', '<rect x="4" y="4" width="16" height="16" rx="5"/><circle cx="12" cy="12" r="3.800"/><path d="M16.500 7.500v.01"/>'],
    youtube: ['#e62117', '<rect x="2.500" y="5.500" width="19" height="13" rx="4"/><path d="M10.500 9.500v5l4-2.500z" fill="#fff"/>'], tiktok: ['#1c1c1e', '<path d="M14 4v11.500a3.500 3.500 0 1 1-3.500-3.500M14 4c.3 2.800 2 4.500 4.800 4.800"/>'],
    whatsapp: ['#25a856', '<path d="M4 20l1.300-4A8 8 0 1 1 8.500 19zM9 9c0 3.500 2.500 6 6 6l.8-1.800-2-1-1 1c-1-.4-1.700-1.100-2-2l1-1-1-2z"/>'], messenger: ['#0084ff', '<path d="M12 4c5 0 8.500 3.200 8.500 7.500S17 19 12 19c-1 0-1.800-.1-2.600-.4L6 20.500v-3.200a7.200 7.200 0 0 1-2.500-5.800C3.500 7.200 7 4 12 4zM7.500 13l3-3 2.500 2 3.500-2.500"/>'],
    email: ['#d63c2f', '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M4 7.500l8 6 8-6"/>'], phone: ['#2c9a4b', '<path d="M6 3.500h3l1.500 4.500-2 1.500a12 12 0 0 0 6 6l1.500-2 4.500 1.500v3c0 1.500-1 2.500-2.500 2.500C10 20.500 3.500 14 3.500 6 3.500 4.500 4.500 3.500 6 3.500z"/>'],
    github: ['#24292f', '<path d="M9 8l-4 4 4 4M15 8l4 4-4 4"/>'], x: ['#111', 'X'], threads: ['#111', '@'], linkedin: ['#0a66c2', 'in'], discord: ['#5865f2', 'D'], pinterest: ['#e60023', 'P'],
    link: ['#607d8b', '<path d="M10 14a4 4 0 0 0 6 .4l3-3a4 4 0 0 0-5.700-5.700L12 7M14 10a4 4 0 0 0-6-.4l-3 3A4 4 0 0 0 10.700 18.300L12 17"/>'],
  };
  function link(m) {
    const a = document.createElement('a'), i = document.createElement('i'), b = document.createElement('b'), s = document.createElement('span'), li = document.createElement('li');
    const [colour, mark] = kinds[m.kind] ?? kinds.link;
    a.href = m.url;
    a.rel = 'noopener';
    i.style.setProperty('--k', colour);
    i.setAttribute('aria-hidden', 'true');
    if (mark.startsWith('<')) i.innerHTML = `<svg viewBox="0 0 24 24">${mark}</svg>`; else i.textContent = mark;
    b.textContent = m.label;
    s.textContent = m.handle;
    a.append(i, b, s);
    li.append(a);
    return li;
  }
  function links(list) {
    if (!$('links')) return;
    const good = list.filter(m => m && typeof m.url === 'string' && /^(https?:\/\/|mailto:|tel:)/i.test(m.url)).map(m => ({url: m.url, label: String(m.label || ''), handle: String(m.handle || ''), kind: String(m.kind || '')}));
    if (good.length) $('links').replaceChildren(...good.map(link));
  }
  if ($('links')) links([...$('links').querySelectorAll('a')].map(a => ({url: a.href, label: a.querySelector('b').textContent, handle: a.querySelector('span').textContent, kind: a.dataset.kind})));

  // ---- what the admin has set in the app. Links: the site's own list if there is
  // one, else those of the developer page with Telegram first.
  const get = async q => {
    const r = await fetch(API + q, {headers: {apikey: KEY}, signal: AbortSignal.timeout?.(15000)});
    if (!r.ok) throw new Error(r.status);
    return r.json();
  };
  async function fresh() {
    const set = await get('app_settings?key=eq.policy&select=value').then(r => JSON.parse(r[0]?.value || '{}')).catch(() => ({}));
    if (set.texts && typeof set.texts === 'object') { own = set.texts; write(); }
    if (!$('links')) return;
    if (Array.isArray(set.links)) return links(set.links);
    const l = await get('developer_links?select=label,handle,url,kind&order=sort.desc,id.desc').catch(() => []);
    links([...l.filter(m => m.kind === 'telegram'), ...l.filter(m => m.kind !== 'telegram')]);
  }

  // ---- stars, clear of the words: a dot beside a Bangla letter can turn it into another one
  let seed = 7;
  const r = () => (seed = seed * 16807 % 2147483647) / 2147483647;
  const spots = Array.from({length: 150}, () => [r(), r() ** 1.500]);
  function stars() {
    const sky = document.querySelector('.sky'), at = sky.getBoundingClientRect();
    const text = [...sky.querySelectorAll('h1,.say,.note,.btn,.door,.scene,header a,button')].map(e => e.getBoundingClientRect());
    $('stars').setAttribute('d', spots.slice(0, Math.min(150, 40 + at.width / 12)).map(([x, y]) => [x * at.width, y * at.height * .8])
      .filter(([x, y]) => !text.some(b => x > b.left - at.left - 10 && x < b.right - at.left + 10 && y > b.top - at.top - 10 && y < b.bottom - at.top + 10))
      .map(([x, y]) => `M${x.toFixed(0)} ${y.toFixed(0)}h.01`).join(''));
  }
  // the "Desktop site" switch of a phone browser: a wide page on a small screen
  const far = () => root.classList.toggle('far', matchMedia('(pointer: coarse)').matches && innerWidth > 860 && (Math.min(screen.width, screen.height) < 600 || (visualViewport?.scale ?? 1) < .7));
  far();
  addEventListener('load', far);

  const seen = new IntersectionObserver(l => { for (const x of l) x.target.classList.toggle('on', x.isIntersecting); });
  for (const a of document.querySelectorAll('.art,.scene')) seen.observe(a);

  let saved;
  try { saved = localStorage.getItem('noor-lang'); } catch {}
  const asked = new URLSearchParams(location.search).get('lang');
  if (!to) en = (asked || saved) === 'en';
  if (asked && !to) try { localStorage.setItem('noor-lang', en ? 'en' : 'bn'); } catch {} // the next page follows
  write();
  go();
  const size = new ResizeObserver(stars);
  size.observe(document.querySelector('.sky'));
  $('lang').onclick = () => {
    if (to) return location.assign(to + location.hash);
    en = !en;
    write();
    stars();
    try { localStorage.setItem('noor-lang', en ? 'en' : 'bn'); } catch {}
  };
  fresh();
}
