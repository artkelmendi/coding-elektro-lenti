const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const root = document.documentElement;
const wide = matchMedia('(min-width: 960px)');

const still = matchMedia('(prefers-reduced-motion: reduce)').matches || navigator.connection?.saveData;

/* ---------- Smooth scroll (mouse and trackpad; phones keep their own) ---------- */
let lenis = null;
if (window.Lenis && !still && matchMedia('(hover: hover) and (pointer: fine)').matches) {
  lenis = new window.Lenis({ lerp: .13, anchors: true });
  // the loop runs only while something is moving
  let on = false, calm = 0;
  const loop = t => {
    lenis.raf(t);
    calm = lenis.isScrolling ? 0 : calm + 1;
    if (calm < 12) requestAnimationFrame(loop); else on = false;
  };
  const wake = () => { calm = 0; if (!on) { on = true; lenis.time = performance.now(); requestAnimationFrame(loop); } };
  addEventListener('wheel', wake, { passive: true });
  addEventListener('click', wake);
}
const lock = on => { root.style.overflow = on ? 'hidden' : ''; if (lenis) on ? lenis.stop() : lenis.start(); };

/* ---------- Hero: signals run along the cables ---------- */
const scene = $('#scene'), dots = $('#dots'), plug = $('#plug');
const wireIn = $$('.cb.in .b', scene), wireOut = $$('.cb.out .b', scene), pinsAll = $$('.pin', scene);
let live = [], heroSeen = true;
function flow() {
  live.forEach(a => a.cancel());
  dots.textContent = ''; live = [];
  if (still) return;
  const box = scene.getBoundingClientRect(), u = $('.lay', scene).clientWidth / 900;
  const edge = (root.clientWidth - box.left) / u + 30, cycle = 5200;
  // [cable, runs towards the chip, start in ms]: code goes in through the plug, results come out
  const plan = [[wireIn[5], 1, 0], [wireIn[2], 1, 350], [wireIn[0], 1, 2600], [wireOut[6], 0, 1250], [wireOut[0], 0, 1450], [wireOut[1], 0, 1900], [wireOut[8], 0, 3900], [wireOut[3], 0, 4100]];
  for (const [path, inward, delay] of plan) {
    const len = path.getTotalLength(), pts = [];
    for (let l = 0; l <= len; l += 14) { const p = path.getPointAtLength(l); if (p.x > edge) break; pts.push(p); }
    if (inward) pts.reverse();
    const span = Math.min(.96, pts.length * 14 / .5 / cycle);
    const frames = pts.map((p, i) => ({ transform: `translate(${(p.x * u).toFixed(1)}px,${(p.y * u).toFixed(1)}px)`, opacity: i && i < pts.length - 1 ? 1 : 0, offset: span * i / (pts.length - 1) }));
    frames.push({ transform: frames.at(-1).transform, opacity: 0, offset: 1 });
    const a = dots.appendChild(document.createElement('i')).animate(frames, { duration: cycle, delay, iterations: Infinity });
    if (!heroSeen) a.pause();
    live.push(a);
  }
}
const wave = run => pinsAll.forEach((p, i) => run(p, [{ fill: '#fff' }, { fill: '#22c55e', offset: .3 }, { fill: '#fff' }], { duration: 620, delay: (i < 6 ? 0 : 260) + i * 20 }));
plug.addEventListener('click', () => {
  const off = scene.classList.toggle('off');
  plug.setAttribute('aria-pressed', !off);
  if (off || still) return;
  wave((el, k, o) => el.animate(k, { ...o, delay: o.delay + 260 }));
  setTimeout(flow, 300);
});
new IntersectionObserver(es => { heroSeen = es.at(-1).isIntersecting; live.forEach(a => heroSeen ? a.play() : a.pause()); }).observe(scene);
let wait = 0, lastW = innerWidth;
addEventListener('resize', () => { if (innerWidth === lastW) return; lastW = innerWidth; clearTimeout(wait); wait = setTimeout(flow, 250); });

/* ---------- Intro ---------- */
async function intro() {
  if (!root.classList.contains('intro')) return flow();
  const list = [], skips = ['wheel', 'keydown', 'pointerdown', 'touchmove'];
  let done = false;
  const end = () => {
    if (done) return;
    done = true;
    clearTimeout(window.__intro);
    root.classList.remove('intro', 'go');
    list.forEach(a => a.cancel());
    skips.forEach(t => removeEventListener(t, end));
    flow();
  };
  const run = (el, frames, o) => { const a = el.animate(frames, { fill: 'both', ...o }); list.push(a); return a; };
  await Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 1200))]);
  if (document.hidden || scrollY > 40) return end();
  const OUT = 'cubic-bezier(.16,1,.3,1)', INOUT = 'cubic-bezier(.6,0,.2,1)';
  const u = $('.lay', scene).clientWidth / 900, edge = (root.clientWidth - scene.getBoundingClientRect().left) / u;
  root.classList.add('go');

  // 1. the board is dark; cables run in from the edge of the screen and from the plug to the pins
  const mono = $('.mono', scene), car = $('.car', scene);
  run(mono, [{ opacity: .14 }, { opacity: 1 }], { duration: 420, delay: 1620 });
  run(car, [{ clipPath: 'inset(0 100% 0 0)' }, { clipPath: 'inset(0 0 0 0)' }], { duration: 720, delay: 1780, easing: INOUT });
  $$('.cb', scene).forEach((g, i) => {
    const inward = g.classList.contains('in'), path = $('.b', g), len = path.getTotalLength();
    const seen = Math.min(len, inward ? len : (edge - path.getPointAtLength(0).x) * 1.25 + 160);
    $$('path', g).forEach(p => {
      p.style.strokeDasharray = `${len} ${len}`;
      run(p, [{ strokeDashoffset: -seen }, { strokeDashoffset: 0 }], { duration: 820, delay: 120 + (i % 7) * 60, easing: INOUT });
    });
  });
  // 2. the plug clicks in
  run(plug, [
    { transform: `translateX(${-62 * u}px)` },
    { transform: `translateX(${-76 * u}px)`, offset: .45, easing: 'cubic-bezier(.7,0,.9,.6)' },
    { transform: `translateX(${4 * u}px)`, offset: .82 },
    { transform: 'none' },
  ], { duration: 560, delay: 900 });
  run($('.led', scene), [{ fill: '#48616f' }, { fill: '#22c55e' }], { duration: 80, delay: 1370 });
  // 3. power reaches the pins one by one, then the logo
  pinsAll.forEach((p, i) => run(p, [{ opacity: .3 }, { opacity: 1 }], { duration: 160, delay: 1440 + (i < 6 ? 0 : 200) + i * 20 }));
  wave((el, k, o) => run(el, k, { ...o, delay: o.delay + 1440 }));
  // 4. the words
  $$('.ln>span').forEach((l, i) => run(l, [{ transform: 'translateY(114%)' }, { transform: 'none' }], { duration: 900, delay: 1250 + i * 110, easing: OUT }));
  run($('#top'), [{ opacity: 0 }, { opacity: 1 }], { duration: 500, delay: 1500 });
  const last = run($('.say'), [{ opacity: 0, transform: 'translateY(14px)' }, { opacity: 1, transform: 'none' }], { duration: 800, delay: 1750, easing: OUT });

  skips.forEach(t => addEventListener(t, end, { passive: true, once: true }));
  last.finished.then(end, () => {});
}
intro();

/* ---------- Before / after ---------- */
const face = $('#face'), wipe = $('#wipe'), wipeIn = $('#wipeIn'), cut = $('#cut'), grip = $('#grip');
let pos = 40, aim = 40, raf = 0, pull = .28;
function paint() {
  wipe.style.transform = `translateX(${pos}%)`;
  wipeIn.style.transform = `translateX(${-pos}%)`;
  cut.style.transform = `translateX(${pos}%)`;
}
function glide() {
  pos += (aim - pos) * pull;
  if (Math.abs(aim - pos) < .1) { pos = aim; raf = 0; } else raf = requestAnimationFrame(glide);
  paint();
}
function go(x, p = .28) {
  pull = p;
  aim = Math.max(0, Math.min(100, x));
  grip.setAttribute('aria-valuenow', Math.round(aim));
  if (!raf) raf = requestAnimationFrame(glide);
}
let held = false;
const at = e => { const r = face.getBoundingClientRect(); return (e.clientX - r.left) / r.width * 100; };
face.addEventListener('pointerdown', e => {
  if (e.button) return;
  held = true;
  face.setPointerCapture(e.pointerId);
  if (e.pointerType === 'mouse') go(at(e));
});
face.addEventListener('pointermove', e => held && go(at(e)));
for (const t of ['pointerup', 'pointercancel', 'lostpointercapture']) face.addEventListener(t, () => { held = false; });
grip.addEventListener('keydown', e => {
  const step = { ArrowLeft: -5, ArrowDown: -5, ArrowRight: 5, ArrowUp: 5, Home: -100, End: 100 }[e.key];
  if (step) { e.preventDefault(); go(aim + step); }
});
if (!still) {
  // starts on "before" and slides to the middle the first time it is seen
  pos = aim = 100; paint();
  const once = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { once.disconnect(); if (aim === 100) go(40, .06); } }, { threshold: .55 });
  once.observe(face);
}

/* ---------- Header, phone bar ---------- */
const top = $('#top'), bar = $('#bar');
const track = $('#konvertimi'), shots = $$('.shot'), steps = $$('.step'), marks = $$('.count i');
let step = 0, tick = 0;
function onScroll() {
  tick = 0;
  top.classList.toggle('solid', scrollY > 40);
  const r = track.getBoundingClientRect(), h = innerHeight;
  if (r.top < h && r.bottom > 0) {
    const p = -r.top / (r.height - h);
    const n = Math.max(0, Math.min(shots.length - 1, Math.floor(p * shots.length)));
    if (n !== step) {
      step = n;
      [shots, steps].forEach(l => l.forEach((el, i) => el.classList.toggle('on', i === n)));
      marks.forEach((el, i) => el.classList.toggle('on', i <= n));
    }
  }
}
marks[0].classList.add('on');
addEventListener('scroll', () => { if (!tick) tick = requestAnimationFrame(onScroll); }, { passive: true });
onScroll();

const showBar = { hero: true, contact: false };
const barWatch = new IntersectionObserver(es => {
  es.forEach(e => { showBar[e.target.id === 'fillimi' ? 'hero' : 'contact'] = e.isIntersecting; });
  bar.classList.toggle('up', !showBar.hero && !showBar.contact);
});
barWatch.observe($('#fillimi')); barWatch.observe($('#kontakt'));

/* ---------- Try the functions ---------- */
const dash = $('#dash'), dvid = $('#dvid'), sws = $$('.sw');
let touched = false, dashSeen = false;
const film = () => { if (dash.classList.contains('vid') && dashSeen) dvid.play().catch(() => {}); else dvid.pause(); };
function flip(b) {
  const on = b.getAttribute('aria-checked') !== 'true';
  b.setAttribute('aria-checked', on);
  dash.classList.toggle(b.dataset.f, on);
  if (b.dataset.f === 'vid') film();
}
sws.forEach(b => b.addEventListener('click', () => { touched = true; flip(b); }));
new IntersectionObserver(es => { dashSeen = es.at(-1).isIntersecting; film(); }).observe(dash);
if (!still) {
  // ignition: the needles sweep once, then the first function turns itself on
  const start = new IntersectionObserver(es => {
    if (!es.some(e => e.isIntersecting)) return;
    start.disconnect();
    $$('.nd', dash).forEach(n => n.animate([
      { transform: 'rotate(-120deg)', easing: 'cubic-bezier(.5,0,.3,1)' }, { transform: 'rotate(120deg)', offset: .5, easing: 'cubic-bezier(.5,0,.2,1)' }, { transform: `rotate(${n.style.getPropertyValue('--a')})` },
    ], { duration: 1500 }));
    setTimeout(() => { if (!touched) flip(sws[0]); }, 1900);
  }, { threshold: .6 });
  start.observe(dash);
}

/* ---------- Services menu ---------- */
const rows = $$('.row');
// desktop: always one open. phone: each row opens and closes alone, so nothing jumps under the thumb
function open(i) {
  rows.forEach((row, j) => {
    const was = row.classList.contains('on'), on = wide.matches ? j === i : j === i ? !was : was;
    row.classList.toggle('on', on);
    row.nextElementSibling.classList.toggle('on', on);
    $('button', row).setAttribute('aria-expanded', on);
  });
}
rows.forEach((row, i) => {
  const b = $('button', row);
  b.addEventListener('click', () => open(i));
  b.addEventListener('pointerenter', e => { if (wide.matches && e.pointerType === 'mouse') open(i); });
  b.addEventListener('focus', () => { if (wide.matches) open(i); });
});
wide.addEventListener('change', () => { if (wide.matches) open(Math.max(0, rows.findIndex(r => r.classList.contains('on')))); });

/* ---------- Works: photos settle as they arrive ---------- */
const seen = new IntersectionObserver(es => es.forEach(e => {
  if (e.isIntersecting) { e.target.classList.add('seen'); seen.unobserve(e.target); }
}), { rootMargin: '0px 0px -12% 0px' });
$$('.job').forEach(j => seen.observe(j));

/* ---------- Reels play only while on screen ---------- */
if (!still) {
  const play = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) e.target.play().catch(() => {}); else e.target.pause();
  }), { threshold: .6 });
  $$('.reel video').forEach(v => play.observe(v));
}

/* ---------- HD viewer ---------- */
const view = $('#view'), vImg = $('#vImg'), vPins = $('#vPins');
let job = null, shot = 1;
const srcOf = n => `img/${job.dataset.k}-${n}.webp`;
function put(n) {
  const max = +job.dataset.n;
  shot = (n - 1 + max) % max + 1;
  vImg.src = srcOf(shot);
  vImg.alt = `${job.dataset.t}, foto ${shot} nga ${max}`;
  [...vPins.children].forEach((p, i) => p.classList.toggle('on', i === shot - 1));
  if (max > 1) new Image().src = srcOf(shot % max + 1);
}
const morph = async (from, to, change) => {
  if (!document.startViewTransition || still) return change();
  from.style.viewTransitionName = 'foto';
  const t = document.startViewTransition(async () => {
    from.style.viewTransitionName = '';
    change();
    to.style.viewTransitionName = 'foto';
    if (to === vImg) await Promise.race([vImg.decode().catch(() => {}), new Promise(r => setTimeout(r, 500))]);
  });
  await t.finished.catch(() => {});
  to.style.viewTransitionName = '';
};
$$('[data-k]').forEach(j => j.addEventListener('click', () => {
  job = j;
  $('#vT').textContent = j.dataset.t;
  $('#vD').textContent = j.dataset.d;
  vPins.innerHTML = '<i></i>'.repeat(+j.dataset.n);
  view.classList.toggle('solo', j.dataset.n === '1');
  morph($('img', j), vImg, () => { put(1); view.showModal(); lock(true); });
}));
const shut = () => morph(vImg, $('img', job), () => view.close());
// for about half a second after a fast flick phones drop the click but not the touch, so touch acts on release
const press = (b, act) => {
  let last = -1e4;
  b.addEventListener('pointerup', e => {
    if (e.pointerType !== 'touch') return;
    const r = b.getBoundingClientRect();
    if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) return;
    last = e.timeStamp; act();
  });
  b.addEventListener('click', e => { if (e.timeStamp - last > 700) act(); });
};
press($('#vX'), shut);
press($('#vPrev'), () => put(shot - 1));
press($('#vNext'), () => put(shot + 1));
view.addEventListener('close', () => lock(false));
view.addEventListener('cancel', e => { e.preventDefault(); shut(); });
view.addEventListener('keydown', e => {
  if (e.key === 'ArrowRight') put(shot + 1);
  if (e.key === 'ArrowLeft') put(shot - 1);
});
let sx = null;
$('.v-pic').addEventListener('pointerdown', e => { sx = e.clientX; });
$('.v-pic').addEventListener('pointerup', e => {
  if (sx === null) return;
  const d = e.clientX - sx; sx = null;
  if (Math.abs(d) > 45 && job.dataset.n > 1) put(shot + (d < 0 ? 1 : -1));
  else if (Math.abs(d) < 6 && e.target !== vImg) shut();
});

/* ---------- WhatsApp sentence ---------- */
const ask = $('#ask');
$$('select', ask).forEach(s => {
  const show = () => { s.previousElementSibling.textContent = s.selectedOptions[0].text; };
  s.addEventListener('change', show); show();
});
ask.addEventListener('submit', e => {
  e.preventDefault();
  const v = n => ask.elements[n].value;
  const text = `Përshëndetje, kam një ${v('vetura')} nga ${v('vendi')} dhe kërkoj ${v('sherbimi')}.`;
  window.open(`https://wa.me/38343755227?text=${encodeURIComponent(text)}`, '_blank', 'noopener');
});

/* ---------- Cookie info ---------- */
const cookie = $('#cookie'), priv = $('#priv'), KEY = 'cel-njoftimi';
const read = () => { try { return localStorage.getItem(KEY); } catch { return null; } };
const seenIt = () => { try { localStorage.setItem(KEY, '1'); } catch { /* private window */ } cookie.classList.add('wait'); setTimeout(() => { cookie.hidden = true; }, 350); };
if (!read()) setTimeout(() => {
  cookie.classList.add('wait'); cookie.hidden = false;
  requestAnimationFrame(() => requestAnimationFrame(() => cookie.classList.remove('wait')));
}, root.classList.contains('intro') ? 4600 : 1200);
$('#cookieOk').addEventListener('click', seenIt);
$$('[data-priv]').forEach(b => b.addEventListener('click', () => { priv.showModal(); lock(true); }));
$('#privX').addEventListener('click', () => priv.close());
priv.addEventListener('click', e => { if (e.target === priv) priv.close(); });
priv.addEventListener('close', () => { lock(false); if (!cookie.hidden) seenIt(); });
