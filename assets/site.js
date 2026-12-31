'use strict';

const page = document.documentElement;
page.classList.add('interactive');

// All visual motion respects both the system preference and the visitor's choice.
const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
let userPaused = false;
try { userPaused = localStorage.getItem('zida-motion') === 'paused'; } catch {}
let paused = userPaused || reducedMotion.matches;
const motionButton = document.querySelector('.motion-toggle');
function syncMotion() {
  paused = userPaused || reducedMotion.matches;
  page.classList.toggle('motion-paused', paused);
  if (motionButton) {
    motionButton.hidden = false;
    motionButton.setAttribute('aria-pressed', String(paused));
    motionButton.querySelector('span').textContent = page.lang === 'en'
      ? (paused ? 'Motion paused' : 'Pause motion') : (paused ? '动效已暂停' : '暂停动效');
    motionButton.title = reducedMotion.matches
      ? (page.lang === 'en' ? 'Reduced motion is enabled in your system' : '系统已启用减少动态效果')
      : (page.lang === 'en' ? 'Toggle visual motion' : '切换视觉动效');
  }
  document.dispatchEvent(new Event('motionchange'));
}
motionButton?.addEventListener('click', () => {
  userPaused = !userPaused;
  try { localStorage.setItem('zida-motion', userPaused ? 'paused' : 'playing'); } catch {}
  syncMotion();
});
reducedMotion.addEventListener('change', syncMotion);
syncMotion();

if ('IntersectionObserver' in window) {
  const reveal = new IntersectionObserver(entries => {
    for (const entry of entries) if (entry.isIntersecting) {
      entry.target.classList.remove('pending');
      reveal.unobserve(entry.target);
    }
  }, { threshold: 0.08 });
  for (const element of document.querySelectorAll('.reveal')) {
    if (element.getBoundingClientRect().top > innerHeight && !paused) {
      element.classList.add('pending');
      reveal.observe(element);
    }
  }
}
let scrollQueued = false;
function progress() {
  const total = page.scrollHeight - innerHeight;
  page.style.setProperty('--progress', total > 0 ? String(scrollY / total) : '0');
  scrollQueued = false;
}
addEventListener('scroll', () => {
  if (!scrollQueued) { scrollQueued = true; requestAnimationFrame(progress); }
}, { passive: true });
progress();

const poolButton = document.querySelector('.pool-toggle');
poolButton?.addEventListener('click', () => {
  const demo = poolButton.closest('.ranking-demo');
  const expanded = demo.classList.toggle('pool-expanded');
  poolButton.setAttribute('aria-pressed', String(expanded));
  poolButton.textContent = page.lang === 'en'
    ? (expanded ? 'Restore the original pool' : 'Add a stronger candidate')
    : (expanded ? '还原原始候选集合' : '加入更强的候选');
  demo.querySelector('.pool-result').textContent = page.lang === 'en'
    ? (expanded ? 'Review A: rank 2 of 3. Score: still 7.2.' : 'Review A: rank 1 of 2. Score: 7.2.')
    : (expanded ? '评论 A：3 项中排名第 2，分数仍为 7.2。' : '评论 A：2 项中排名第 1，分数 7.2。');
});

// A lightweight 3D point field, rendered locally without a WebGL dependency.
// The three geometric views illustrate related directions, not measured data.
function initConstellation() {
  const canvas = document.getElementById('constellation');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  if (!ctx) return;
  const n = 168, tau = Math.PI * 2;
  const shapes = [[], [], []];
  for (let i = 0; i < n; i++) {
    const y = 1 - 2 * (i + 0.5) / n;
    const r = Math.sqrt(1-y*y), phi = i * Math.PI * (3-Math.sqrt(5));
    shapes[0].push([r*Math.cos(phi), y, r*Math.sin(phi)]);
    const a = (i % 84) / 84 * tau * 2.15 + (i >= 84 ? Math.PI : 0);
    shapes[1].push([Math.cos(a)*0.64, (i%84)/83*1.8-0.9, Math.sin(a)*0.64]);
    const face = i % 6, u = Math.floor(i/6)%7/6*1.5-.75, v = Math.floor(i/42)/3*1.5-.75;
    shapes[2].push(face < 2 ? [face ? .75:-.75,u,v] : face < 4 ? [u,face===3?.75:-.75,v] : [u,v,face===5?.75:-.75]);
  }
  const links = shapes.map(points => {
    const edges = new Set();
    for (let i=0; i<n; i++) {
      const nearest = points.map((p,j) => ({j,d:p.reduce((s,v,k)=>s+(v-points[i][k])**2,0)}))
        .filter(p=>p.j!==i).sort((a,b)=>a.d-b.d).slice(0,3);
      for (const {j} of nearest) edges.add(Math.min(i,j)+','+Math.max(i,j));
    }
    return [...edges].map(s=>s.split(',').map(Number));
  });
  let mode=0, points=shapes[0].map(p=>p.slice()), width=0, height=0;
  let angle=.35, pointerX=0, pointerY=0, frame=0, last=0, visible=true;
  const colors = [[132,170,255],[116,219,219],[188,168,255]];
  function paint(advance) {
    if (!width || !height) return;
    if (advance) angle += .0026;
    ctx.clearRect(0,0,width,height);
    const color=colors[mode], rgb=color.join(',');
    const halo=ctx.createRadialGradient(width*.5,height*.5,0,width*.5,height*.5,height*.53);
    halo.addColorStop(0,`rgba(${rgb},.11)`); halo.addColorStop(1,`rgba(${rgb},0)`);
    ctx.fillStyle=halo;ctx.fillRect(0,0,width,height);
    const scale=Math.min(width*.37,height*.43), ay=angle+pointerX*.25, ax=.2+pointerY*.14;
    const projected=points.map((p,i)=>{
      for(let k=0;k<3;k++) p[k] += (shapes[mode][i][k]-p[k])*(advance?.075:1);
      const x=p[0]*Math.cos(ay)+p[2]*Math.sin(ay), zz=p[2]*Math.cos(ay)-p[0]*Math.sin(ay);
      const y=p[1]*Math.cos(ax)-zz*Math.sin(ax), z=zz*Math.cos(ax)+p[1]*Math.sin(ax);
      const perspective=3.8/(3.8-z);
      return {x:width*.5+x*scale*perspective,y:height*.5+y*scale*perspective,z};
    });
    ctx.lineWidth=.65;
    for(const [a,b] of links[mode]) {
      const p=projected[a],q=projected[b], alpha=.055+((p.z+q.z)*.25+.5)*.22;
      ctx.strokeStyle=`rgba(${rgb},${alpha})`;ctx.beginPath();ctx.moveTo(p.x,p.y);ctx.lineTo(q.x,q.y);ctx.stroke();
    }
    projected.forEach((p,i)=>{
      const front=(p.z+1.25)/2.5;
      ctx.fillStyle=`rgba(${rgb},${.25+front*.7})`;ctx.beginPath();ctx.arc(p.x,p.y,.9+front*.9,0,tau);ctx.fill();
      if(i%29===0) {ctx.fillStyle=`rgba(${rgb},.13)`;ctx.beginPath();ctx.arc(p.x,p.y,5+front*3,0,tau);ctx.fill();}
    });
    ctx.strokeStyle=`rgba(${rgb},.13)`;ctx.lineWidth=.8;
    ctx.beginPath();ctx.ellipse(width*.5,height*.5,scale*1.29,scale*.39,-.32,0,tau);ctx.stroke();
    const orbit=angle*1.8, xx=Math.cos(orbit)*scale*1.29, yy=Math.sin(orbit)*scale*.39;
    ctx.fillStyle=`rgba(${rgb},.85)`;ctx.beginPath();ctx.arc(width*.5+xx*Math.cos(-.32)-yy*Math.sin(-.32),height*.5+xx*Math.sin(-.32)+yy*Math.cos(-.32),2.5,0,tau);ctx.fill();
  }
  function tick(time) {
    frame=0;
    if(paused||!visible||document.hidden) return;
    if(time-last>32) {paint(true);last=time;}
    frame=requestAnimationFrame(tick);
  }
  function resume() {
    if(frame) cancelAnimationFrame(frame);
    frame=0;
    if(paused) paint(false);
    else if(visible&&!document.hidden) frame=requestAnimationFrame(tick);
  }
  function resize() {
    const bounds=canvas.getBoundingClientRect();width=bounds.width;height=bounds.height;
    const dpr=Math.min(devicePixelRatio||1,2);
    canvas.width=Math.round(width*dpr);canvas.height=Math.round(height*dpr);
    ctx.setTransform(dpr,0,0,dpr,0,0);paint(false);
  }
  new ResizeObserver(resize).observe(canvas);
  if('IntersectionObserver' in window) new IntersectionObserver(entries=>{
    visible=entries[0].isIntersecting;resume();
  }).observe(canvas);
  canvas.addEventListener('pointermove',e=>{
    if(paused||e.pointerType==='touch') return;
    const b=canvas.getBoundingClientRect();pointerX=(e.clientX-b.left)/b.width-.5;pointerY=(e.clientY-b.top)/b.height-.5;
  });
  canvas.addEventListener('pointerleave',()=>{pointerX=0;pointerY=0;});
  for(const button of document.querySelectorAll('[data-theme]')) button.addEventListener('click',()=>{
    mode=Number(button.dataset.theme);
    document.querySelectorAll('[data-theme]').forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
    document.getElementById('theme-question').textContent=button.dataset.question;
    document.getElementById('theme-detail').textContent=button.dataset.detail;
    if(paused) paint(false);
  });
  document.addEventListener('motionchange',resume);
  document.addEventListener('visibilitychange',resume);
  resize();resume();
}
initConstellation();

const atlasButtons = Array.from(document.querySelectorAll('[data-plate]'));
for (const button of atlasButtons) {
  button.addEventListener('click', () => {
    const chosen = button.dataset.plate;
    for (const item of atlasButtons) {
      item.setAttribute('aria-pressed', String(item === button));
    }
    for (const slide of document.querySelectorAll('[data-slide]')) {
      slide.hidden = slide.dataset.slide !== chosen;
    }
    if (chosen !== '2') document.querySelector('.film video')?.pause();
  });
}

for (const button of document.querySelectorAll('[data-change]')) {
  button.addEventListener('click', () => {
    const study = button.closest('.study');
    const alternate = study.dataset.state === 'initial';
    study.dataset.state = alternate ? 'alternate' : 'initial';
    study.querySelector('[data-changing] strong').textContent = alternate ? study.dataset.alternate : study.dataset.initial;
    study.querySelector('.readout b').textContent = alternate ? study.dataset.claimB : study.dataset.claimA;
    study.querySelector('.state-label').textContent = alternate ? study.dataset.statusB : study.dataset.statusA;
    study.querySelector('.node').textContent = alternate ? study.dataset.symbolB : study.dataset.symbolA;
    button.textContent = alternate ? study.dataset.restore : study.dataset.toggle;
  });
}

function showLinkedFilm() {
  if (location.hash === '#robot-demo') atlasButtons[2]?.click();
}
showLinkedFilm();
window.addEventListener('hashchange', showLinkedFilm);
document.querySelector('a.cover.footage')?.addEventListener('click', () => atlasButtons[2]?.click());

for (const button of document.querySelectorAll('.copy-citation')) {
  button.hidden = false;
  button.addEventListener('click', async () => {
    const citation = button.closest('details');
    const text = citation.querySelector('pre');
    const feedback = citation.querySelector('.feedback');
    try {
      await navigator.clipboard.writeText(text.textContent);
      feedback.textContent = page.lang === 'en' ? 'Copied.' : '已复制。';
    } catch {
      const selection = window.getSelection();
      const range = document.createRange();
      range.selectNodeContents(text);
      selection.removeAllRanges();
      selection.addRange(range);
      feedback.textContent = page.lang === 'en' ? 'Text selected. Use your copy command.' : '已选中引用文本，可直接复制。';
    }
  });
}

// Filters compose across topic, publication type, and free text. URL state is
// shareable and survives language changes; without JS every record is readable.
const filters = document.querySelector('.filters');
if (filters) {
  const search = document.getElementById('search');
  const type = document.getElementById('publication-type');
  const topicSelect = document.getElementById('research-topic');
  const buttons = [...filters.querySelectorAll('[data-topic]')];
  const records = [...document.querySelectorAll('.paper')];
  const normalize = text => text.toLocaleLowerCase().replace(/[‐‑–—]/g, '-').trim();
  const entries = records.map(node => ({node, text:normalize(node.textContent+' '+(node.dataset.search||''))}));
  const initial = new URLSearchParams(location.search);
  let topic = buttons.some(b => b.dataset.topic === initial.get('topic')) ? initial.get('topic') : 'all';
  const requestedType = initial.get('type') === 'accepted' ? 'papers' : initial.get('type');
  type.value = [...type.options].some(o => o.value === requestedType) ? requestedType : 'all';
  search.value = initial.get('q') || '';
  const print = document.getElementById('print-index');
  const compact = document.getElementById('compact-view');
  print.hidden = compact.hidden = false;
  print.addEventListener('click', () => window.print());
  compact.addEventListener('click', () => {
    const on = document.querySelector('.library-main').classList.toggle('compact');
    compact.setAttribute('aria-pressed', String(on));
  });
  function update() {
    const terms = normalize(search.value).split(/\s+/).filter(Boolean);
    let count = 0;
    for (const {node,text} of entries) {
      const match = (type.value === 'all' || node.dataset.type === type.value || node.dataset.group === type.value)
        && (topic === 'all' || node.dataset.topics.split(' ').includes(topic))
        && terms.every(term => text.includes(term));
      node.hidden = !match;
      if (match) count++;
    }
    buttons.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.topic === topic)));
    topicSelect.value = topic;
    document.getElementById('matches').textContent = page.lang === 'en'
      ? count + (count === 1 ? ' record' : ' records') + ' / ' + records.length
      : '共 ' + count + ' 项 / 全部 ' + records.length + ' 项';
    document.getElementById('empty').hidden = count > 0;
    const url = new URL(location.href);
    for (const [key,value] of [['topic',topic],['type',type.value],['q',search.value.trim()]]) {
      if (!value || value === 'all') url.searchParams.delete(key);
      else url.searchParams.set(key,value);
    }
    if (location.href !== url.href) history.replaceState(null,'',url);
    const languageLink = document.querySelector('.lang');
    const translation = new URL(languageLink.href);
    translation.search = url.search; translation.hash = url.hash;
    languageLink.href = translation.href;
  }
  function revealAnchor() {
    const target = document.getElementById(location.hash.slice(1))?.closest('.paper');
    if (!target) return;
    if (target?.hidden) {
      search.value = ''; topic = type.value = 'all'; update();
    }
    // Revealing the filters can change layout after the browser's native jump.
    // Align long records at their heading once the final layout is available.
    requestAnimationFrame(() => target.scrollIntoView({behavior:'instant', block:'start'}));
    const languageLink = document.querySelector('.lang');
    const translation = new URL(languageLink.href);
    translation.hash = location.hash;
    languageLink.href = translation.href;
  }
  document.querySelectorAll('.paper-links a[href^="#"]').forEach(link => {
    link.addEventListener('click', event => {
      if (event.button || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      if (link.hash === location.hash) { event.preventDefault(); revealAnchor(); }
    });
  });
  buttons.forEach(b => b.addEventListener('click', () => {topic = b.dataset.topic; update();}));
  type.addEventListener('change',update);
  topicSelect.addEventListener('change', () => {topic = topicSelect.value; update();});
  search.addEventListener('input',update);
  document.getElementById('reset-filters').addEventListener('click', () => {
    search.value = ''; topic = type.value = 'all'; update(); search.focus();
  });
  window.addEventListener('hashchange',revealAnchor);
  filters.hidden = false;
  update(); revealAnchor();
}
