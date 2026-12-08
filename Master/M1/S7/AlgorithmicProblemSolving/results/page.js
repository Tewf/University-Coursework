/* Draws the course page's results from results.json, which build_data.py writes from each APP's own benchmark. */
import { barChart, lineChart } from '../../../../../site/chart.js';

const NS = 'http://www.w3.org/2000/svg';
const data = await (await fetch(new URL('results.json', import.meta.url))).json();
const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
const int = v => Math.round(v).toLocaleString('en');

function el(tag, attrs = {}) {
  const n = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) n.setAttribute(k, v);
  return n;
}
function trace(line, seconds) {
  if (still) return;
  const total = line.getTotalLength();
  line.style.strokeDasharray = total;
  line.style.strokeDashoffset = total;
  line.getBoundingClientRect();
  line.style.transition = `stroke-dashoffset ${seconds}s ease-in-out`;
  line.style.strokeDashoffset = 0;
}
function stat(host, rows) {
  host.replaceChildren(...rows.map(([v, k, src]) => {
    const d = document.createElement('div');
    d.className = 'stat';
    for (const [cls, text] of [['v', v], ['k', k], ['src', src]]) {
      const s = document.createElement('span');
      s.className = cls;
      s.textContent = text;
      d.append(s);
    }
    return d;
  }));
}

/* ---- APP1: the maze, walls where there is no door, and its route ---- */
{
  const { side, doors, route } = data.app1.maze;
  const unit = 40, svg = document.getElementById('maze');
  svg.setAttribute('viewBox', `-6 -6 ${side * unit + 12} ${side * unit + 12}`);
  const open = new Set(doors.map(d => d.join(',')));
  const walls = [];
  for (let y = 0; y < side; y++) {
    for (let x = 0; x < side; x++) {
      if (x + 1 < side && !open.has(`${x},${y},${x + 1},${y}`))
        walls.push(`M${(x + 1) * unit} ${y * unit}v${unit}`);
      if (y + 1 < side && !open.has(`${x},${y},${x},${y + 1}`))
        walls.push(`M${x * unit} ${(y + 1) * unit}h${unit}`);
    }
  }
  const frame = el('rect', { x: 0, y: 0, width: side * unit, height: side * unit, class: 'wall' });
  const path = el('path', { d: walls.join(''), class: 'wall' });
  const way = el('polyline', {
    points: route.map(([x, y]) => `${x * unit + unit / 2},${y * unit + unit / 2}`).join(' '), class: 'edge'
  });
  svg.replaceChildren(path, frame, way);
  trace(way, 2.4);
  document.getElementById('maze-status').textContent =
    `${side} x ${side} cells, seed ${data.app1.maze.seed}: the one route crosses ${route.length - 1} doors`;

  const sizes = data.app1.sizes;
  lineChart(document.getElementById('app1-chart'), {
    series: [
      { label: 'Dijkstra', points: sizes.map(r => [r.cells, r.dijkstra]) },
      { label: 'A*, Manhattan', tone: 'accent', points: sizes.map(r => [r.cells, r.astar_manhattan]) },
      { label: 'Tree walk', tone: 'orange', points: sizes.map(r => [r.cells, r.tree_nodes]) }
    ],
    logX: true, logY: true, xLabel: 'cells in the maze', yLabel: 'cells or tree nodes examined',
    formatX: int, formatY: int, xTicks: sizes.map(r => r.cells)
  });
}

/* ---- APP2: exponential recursion against the dynamic programme ---- */
{
  const cost = data.app2.cost.filter(r => typeof r['recursion calls'] === 'number');
  lineChart(document.getElementById('app2-chart'), {
    series: [
      { label: 'Plain recursion', tone: 'accent', points: cost.map(r => [r.N, r['recursion calls']]) },
      { label: 'Dynamic programme', tone: 'orange', points: cost.map(r => [r.N, r['bottom-up iters']]) }
    ],
    logY: true, xLabel: 'stick length N', yLabel: 'calls or iterations',
    formatX: int, formatY: int, xTicks: cost.map(r => r.N)
  });
  const g = data.app2.random_greedy;
  const longest = data.app2.cost[data.app2.cost.length - 1];
  stat(document.getElementById('app2-stats'), [
    [`${g.wrong_percent}%`, `of ${int(g.sticks)} random sticks of length ${g.length} where greedy is not optimal`, 'benchmark.py'],
    [`${g.worst_ratio}`, 'worst greedy over optimum on them, above the proved one half', 'benchmark.py'],
    [`${longest['bottom-up s'] * 1000 < 1000 ? (longest['bottom-up s'] * 1000).toPrecision(3) + ' ms' : longest['bottom-up s'] + ' s'}`,
      `the exact answer at N = ${int(longest.N)}, where recursion would make 2^${longest.N} calls`, 'benchmark.py']
  ]);
}

/* ---- APP3: exact against greedy on the adversarial family ---- */
{
  const family = data.app3.family;
  lineChart(document.getElementById('app3-chart'), {
    series: [
      { label: 'Greedy, first fit', tone: 'accent', points: family.map(r => [r.courses, r.greedy]) },
      { label: 'Maximum flow', tone: 'orange', points: family.map(r => [r.courses, r.exact]) }
    ],
    yMin: 0, xLabel: 'courses in the day', yLabel: 'rooms',
    formatX: int, formatY: int, xTicks: [4, 12, 22, 42, 100], yTicks: [0, 10, 20, 30, 40, 50]
  });
  const hardest = data.app3.greedy.filter(r => r.N === 100).sort((a, b) => b['max prep'] - a['max prep'])[0];
  document.getElementById('app3-random').textContent =
    `but with ${hardest.N} courses and long cleaning delays it is wrong on ${hardest['greedy wrong']} of ` +
    `${hardest.instances} days, by up to ${hardest['worst greedy/exact']} times the rooms`;
}

/* ---- APP4: the board and its four orders ---- */
{
  const { holes, orders, tree_bound } = data.app4.board;
  const NAMES = { 'current order': 'Current order', 'nearest hole': 'Nearest hole', 'double tree': 'Double tree', 'christofides': 'Christofides' };
  const svg = document.getElementById('board');
  const buttons = document.getElementById('board-orders');
  const status = document.getElementById('board-status');
  function pick(name) {
    [...buttons.children].forEach(b => b.setAttribute('aria-pressed', String(b.dataset.o === name)));
    const line = el('polygon', { points: orders[name].order.map(i => `${holes[i][0] * 1000},${holes[i][1] * 1000}`).join(' '), class: 'edge' });
    const dots = el('g');
    holes.forEach(([x, y]) => dots.append(el('circle', { cx: x * 1000, cy: y * 1000, r: 9, class: 'city' })));
    svg.replaceChildren(line, dots);
    trace(line, 1.6);
    status.textContent = `${holes.length} holes, ${NAMES[name]}: length ${orders[name].length.toFixed(2)}, ` +
      `${(orders[name].length / tree_bound).toFixed(2)} times the tree`;
  }
  Object.keys(orders).forEach(name => {
    const b = document.createElement('button');
    b.dataset.o = name;
    b.textContent = NAMES[name];
    b.addEventListener('click', () => pick(name));
    buttons.append(b);
  });
  pick('double tree');

  barChart(document.getElementById('app4-chart'), {
    rows: data.app4.large.filter(r => r.order !== 'tree bound')
      .map(r => ({ label: NAMES[r.order], value: parseFloat(r['length / tree']) }))
      .sort((a, b) => a.value - b.value),
    format: v => `${v.toFixed(2)}x`, alt: r => r.label === 'Double tree', axisLabel: 'length / spanning tree'
  });
}
