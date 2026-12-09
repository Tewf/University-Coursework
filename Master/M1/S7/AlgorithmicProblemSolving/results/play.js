/* The two views a reader can play, replaying traces.json, which build_data.py records from the
   films' own models: APP1's two solvers racing on one maze, APP2's dynamic programme filling its
   table. The course page mounts both; embed/maze/ mounts the race alone. Nothing here decides a
   step; each frame shows the first k records of a trace. */
const NS = 'http://www.w3.org/2000/svg';
const data = await (await fetch(new URL('traces.json', import.meta.url))).json();
const int = v => v.toLocaleString('en');

function el(tag, attrs = {}, text = '') {
  const n = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) n.setAttribute(k, v);
  if (text) n.textContent = text;
  return n;
}
function button(label, onClick) {
  const b = document.createElement('button');
  b.textContent = label;
  b.addEventListener('click', onClick);
  return b;
}

/* A player: a play/pause button and a slider over 0..last, calling draw(k) on every change. */
function player(host, last, draw, label) {
  host.replaceChildren();
  let k = 0, timer = null;
  const slider = Object.assign(document.createElement('input'), { type: 'range', min: 0, max: last, value: 0 });
  slider.setAttribute('aria-label', label);
  const play = button('Play', () => (timer ? stop() : start()));
  function show(v) { k = v; slider.value = v; draw(v); }
  function stop() { clearInterval(timer); timer = null; play.textContent = 'Play'; }
  function start() {
    if (k >= last) show(0);
    play.textContent = 'Pause';
    timer = setInterval(() => (k >= last ? stop() : show(k + 1)), Math.max(40, Math.min(220, 9000 / last)));
  }
  slider.addEventListener('input', () => { stop(); show(+slider.value); });
  host.append(play, button('Step', () => { stop(); show(Math.min(last, k + 1)); }), slider);
  show(0);
  return { stop, end: () => show(last) };
}

/* ---- APP1: A* and the tree walk, one record each per step ---- */

/**
 * Wires the maze race inside root, which holds #race-astar and #race-tree (the two
 * drawings), #race-mazes (the maze picker), #race-controls (the player) and #race-status.
 */
export function mountRace(root) {
  const U = 40;
  const picker = root.querySelector('#race-mazes');
  const controls = root.querySelector('#race-controls');
  const left = root.querySelector('#race-astar'), right = root.querySelector('#race-tree');
  const status = root.querySelector('#race-status');
  let current = null;

  function walls(m) {
    const open = new Set(m.doors.map(d => d.join(',')));
    const d = [];
    for (let y = 0; y < m.height; y++) for (let x = 0; x < m.width; x++) {
      if (x + 1 < m.width && !open.has(`${x},${y},${x + 1},${y}`)) d.push(`M${(x + 1) * U} ${y * U}v${U}`);
      if (y + 1 < m.height && !open.has(`${x},${y},${x},${y + 1}`)) d.push(`M${x * U} ${(y + 1) * U}h${U}`);
    }
    return [el('path', { d: d.join(''), class: 'wall' }),
            el('rect', { x: 0, y: 0, width: m.width * U, height: m.height * U, class: 'wall', fill: 'none' })];
  }
  function frame(svg, m) {
    svg.setAttribute('viewBox', `-6 -6 ${m.width * U + 12} ${m.height * U + 12}`);
    const below = el('g'), above = el('g');
    svg.replaceChildren(below, ...walls(m), above);
    return { below, above };
  }
  const cell = ([x, y], cls) => el('rect', { x: x * U + 3, y: y * U + 3, width: U - 6, height: U - 6, rx: 4, class: cls });
  const box = ([p, q], cls) => el('rect', { x: p[0] * U, y: p[1] * U, width: (q[0] - p[0] + 1) * U, height: (q[1] - p[1] + 1) * U, class: cls });
  function doorCells([, , axis, wall, door]) {
    return axis === 0 ? [[wall, door], [wall + 1, door]] : [[door, wall], [door, wall + 1]];
  }
  const centre = ([x, y]) => `${x * U + U / 2},${y * U + U / 2}`;

  function pick(index) {
    const m = data.app1[index];
    [...picker.children].forEach((b, i) => b.setAttribute('aria-pressed', String(i === index)));
    const a = frame(left, m), t = frame(right, m);
    const last = Math.max(m.astar.length, m.tree.length);
    if (current) current.stop();
    current = player(controls, last, k => {
      const settled = m.astar.slice(0, k);
      a.below.replaceChildren(...settled.map(c => cell(c, 'seen')));
      if (k >= m.astar.length) a.above.replaceChildren(el('polyline', { points: m.route.map(centre).join(' '), class: 'edge' }));
      else a.above.replaceChildren();
      const shown = m.tree.slice(0, k);
      const discarded = shown.filter(e => e[0] === 'discard').map(e => box(m.nodes[e[1]], 'dropped'));
      const entered = shown.filter(e => e[0] === 'enter');
      const lastEnter = entered.length ? [box(m.nodes[entered[entered.length - 1][1]], 'focus')] : [];
      t.below.replaceChildren(...discarded);
      const marks = [];
      for (const e of shown) {
        if (e[0] === 'door') marks.push(...doorCells(m.nodes[e[1]]).map(c => cell(c, 'door')));
        if (e[0] === 'corridor' && e[2].length > 1) marks.push(el('polyline', { points: e[2].map(centre).join(' '), class: 'edge' }));
        if (e[0] === 'corridor' && e[2].length === 1) marks.push(el('circle', { cx: e[2][0][0] * U + U / 2, cy: e[2][0][1] * U + U / 2, r: 7, class: 'dot-orange' }));
      }
      t.above.replaceChildren(...marks, ...lastEnter);
      status.textContent = `Step ${int(k)} of ${int(last)}. A* has settled ${int(settled.length)} of ${int(m.width * m.height)} cells` +
        `${k >= m.astar.length ? ', and reached the exit' : ''}; the tree walk has entered ${int(entered.length)} nodes` +
        `${k >= m.tree.length ? ' and read the whole route' : ''}.`;
    }, 'Step of the race');
  }
  data.app1.forEach((m, i) => picker.append(button(`${m.width} x ${m.height}`, () => pick(i))));
  pick(0);
}

/* ---- APP2: the iterative programme, one (i, j) step at a time, then RecoverCuts ---- */

/**
 * Wires the candy-stick programme inside root, which holds #dp-sticks (the stick picker),
 * #dp-controls (the player), #dp-table (the drawing) and #dp-status.
 */
export function mountStickProgram(root) {
  const picker = root.querySelector('#dp-sticks');
  const controls = root.querySelector('#dp-controls');
  const svg = root.querySelector('#dp-table');
  const status = root.querySelector('#dp-status');
  const W = 46;
  let current = null;

  function pick(index) {
    const r = data.app2[index], n = r.stick.length;
    [...picker.children].forEach((b, i) => b.setAttribute('aria-pressed', String(i === index)));
    const width = (n + 3.2) * W;
    svg.setAttribute('viewBox', `0 0 ${width} ${5 * W}`);
    const last = r.steps.length + r.back.length;
    if (current) current.stop();
    current = player(controls, last, k => {
      const dp = Array(n + 1).fill(0), cut = Array(n + 1).fill(0);
      const done = r.steps.slice(0, Math.min(k, r.steps.length));
      done.forEach(s => { if (s.accepted) { dp[s.i] = s.candidate; cut[s.i] = s.j; } });
      const step = k > 0 && k <= r.steps.length ? r.steps[k - 1] : null;
      const backs = r.back.slice(0, Math.max(0, k - r.steps.length));
      const cutsShown = new Set(backs.filter(b => b.appended).map(b => b.j));
      const parts = [];
      const x = i => W * 2.6 + i * W;
      // the stick: segment k sits between borders k - 1 and k
      for (let s = 1; s <= n; s++) {
        const inPiece = step && s > step.j && s <= step.i;
        parts.push(el('rect', { x: x(s - 1) + 2, y: 6, width: W - 4, height: W - 10, rx: 3,
          class: `${r.stick[s - 1] === '1' ? 'seg-one' : 'seg-zero'}${inPiece ? ' in-piece' : ''}` }));
        parts.push(el('text', { x: x(s - 1) + W / 2, y: 6 + (W - 10) / 2 + 6, 'text-anchor': 'middle', class: 'seg-text' }, r.stick[s - 1]));
      }
      for (const j of cutsShown) parts.push(el('line', { x1: x(j), x2: x(j), y1: 0, y2: W, class: 'cut-mark' }));
      // the table: border i, dp[i], cut[i]; a column is shown once the loop has reached it
      const reached = step ? step.i : (k > r.steps.length ? n : 0);
      [['i', null], ['dp[i]', dp], ['cut[i]', cut]].forEach(([name, row], r0) => {
        const y = W * 1.3 + r0 * W * 0.9;
        parts.push(el("text", { x: W * 1.95, y: y + W * 0.55, 'text-anchor': 'end', class: 'row-name' }, name));
        for (let i = 0; i <= n; i++) {
          const filled = row === null || i <= reached;
          let cls = 'dp-cell';
          if (step && row === dp && i === step.j) cls += ' dp-from';
          if (step && i === step.i && row !== null) cls += ' dp-here';
          if (k > r.steps.length && row === cut && backs.some(b => b.i === i)) cls += ' dp-from';
          parts.push(el('rect', { x: x(i) - W / 2 + 2, y, width: W - 4, height: W * 0.8, rx: 3, class: cls }));
          const value = row === null ? i : row[i];
          if (filled) {
            parts.push(el('text', { x: x(i), y: y + W * 0.55, 'text-anchor': 'middle', class: row === null ? 'row-name' : 'dp-text' }, String(value)));
          }
        }
      });
      svg.replaceChildren(...parts);
      if (k === 0) status.textContent = `Stick ${r.stick}, N = ${n}: dp[i] is the most that the first i segments can sell.`;
      else if (step) {
        status.textContent = `i = ${step.i}, j = ${step.j}: last piece A[${step.j + 1}..${step.i}] has ${step.ones} ones and ` +
          `${step.zeros} zeros, so it ${step.sells ? `sells for ${step.i - step.j}` : 'does not sell'}; candidate dp[${step.j}] + ` +
          `${step.gain} = ${step.candidate} ${step.accepted ? `>= ${step.best_before}: dp[${step.i}] becomes ${step.candidate}, cut[${step.i}] = ${step.j}`
            : `< ${step.best_before}: kept`}.`;
      } else {
        const b = backs[backs.length - 1];
        status.textContent = `RecoverCuts: from border ${b.i}, cut[${b.i}] = ${b.j}` +
          `${b.appended ? `, a cut at ${b.j}` : ', the start'}. ` +
          (backs.length === r.back.length ? `Sold: ${r.dp[n]} of ${n}, cuts ${r.cuts.length ? r.cuts.join(', ') : 'none'}.` : '');
      }
    }, 'Step of the programme');
  }
  data.app2.forEach((r, i) => picker.append(button(r.stick, () => pick(i))));
  pick(data.app2.length - 1);
}
