/* The travelling salesman tour picker, the widget the home shows through
   embed/tsp/ in its carousel: the solver's own tours, drawn from the file its
   evaluation wrote (Master/M1/S7/Programming/TSP/tours.json). The page
   mounting it names the container, the two selects and the data; this module
   draws what the data holds. SVG by hand like site/chart.js: no library, no
   build step, colours read from site/style.css (.edge, .edge.optimal, .city). */

const NS = 'http://www.w3.org/2000/svg';

/** The names the TSP page uses, so both pages call a method the same thing. */
const NAMES = {
  'held-karp': 'Held-Karp',
  'furthest-pair-insertion': 'Furthest pair',
  'greedy-edge': 'Greedy edge',
  'nearest-neighbour': 'Nearest neighbour',
  'random': 'Random',
  'trivial': 'Identity order'
};

function el(tag, attrs = {}) {
  const n = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) n.setAttribute(k, v);
  return n;
}

/** TSPLIB's y grows upwards; the screen's grows downwards. */
const flipped = instance => instance.points.map(([x, y]) => [x, 1000 - y]);

/** One method's tour as the closed polygon through its cities. */
function tourPolygon(instance, method) {
  const pts = flipped(instance);
  return el('polygon', {
    points: instance.tours[method].order.map(i => `${pts[i][0]},${pts[i][1]}`).join(' '),
    class: method === 'held-karp' ? 'edge optimal' : 'edge'
  });
}

/** Draws the polygon once around; with reduced motion it is simply there. */
function traceOnce(line) {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const total = line.getTotalLength();
  line.style.strokeDasharray = total;
  line.style.strokeDashoffset = total;
  line.getBoundingClientRect();  // commit the hidden start before the transition
  line.style.transition = 'stroke-dashoffset 1.6s ease-in-out';
  line.style.strokeDashoffset = 0;
}

/**
 * Wires the home demo: an instance select and a method select above a square
 * tour plot. The chosen method's tour is drawn in orange; where the instance
 * has a Held-Karp tour and the method is not it, the proven optimum is drawn
 * under it in the accent colour, and the status says how far above it the
 * chosen tour sits. Every number shown is read from the file.
 */
export async function mountTourDemo(root, src) {
  const tours = await (await fetch(src)).json();
  const svg = root.querySelector('svg');
  const instanceSelect = document.getElementById('tour-instance');
  const methodSelect = document.getElementById('tour-method');
  const status = document.getElementById('tour-status');
  const legend = document.getElementById('tour-legend');
  const label = instance => `${instance.cities.toLocaleString('en')} cities`;
  const gap = (length, best) => 100 * (length - best) / best;

  tours.instances.forEach(i => {
    const o = document.createElement('option');
    o.value = i.name;
    o.textContent = label(i);
    instanceSelect.append(o);
  });

  let instance = tours.instances[0];
  let method = 'furthest-pair-insertion';  // the solver's default method

  function fillMethods() {
    methodSelect.replaceChildren(...Object.keys(instance.tours).map(m => {
      const o = document.createElement('option');
      o.value = m;
      o.textContent = NAMES[m];
      return o;
    }));
    if (!instance.tours[method]) method = 'furthest-pair-insertion';
    methodSelect.value = method;
  }

  function pick() {
    const exact = instance.tours['held-karp'];
    const tour = tourPolygon(instance, method);
    const parts = [];
    if (exact && method !== 'held-karp') parts.push(tourPolygon(instance, 'held-karp'));
    parts.push(tour);
    const pts = flipped(instance);
    const r = instance.cities > 300 ? 5 : instance.cities > 50 ? 8 : 13;
    const cities = el('g');
    pts.forEach(([x, y]) => cities.append(el('circle', { cx: x, cy: y, r, class: 'city' })));
    parts.push(cities);
    svg.replaceChildren(...parts);
    svg.setAttribute('aria-label',
      `A ${NAMES[method]} tour through ${instance.cities} cities, length ${instance.tours[method].length}`);
    traceOnce(tour);

    const len = instance.tours[method].length;
    let text = `${label(instance)}, ${NAMES[method]}: length ${len.toLocaleString('en')}`;
    if (method === 'held-karp') text += ', the proven optimum';
    else if (exact) text += `, +${gap(len, exact.length).toFixed(1)}% above the proven optimum`;
    else text += '; no exact tour at this size';
    status.textContent = text + '.';

    const keys = [];
    if (exact && method !== 'held-karp') keys.push(['var(--accent)', 'proven optimum']);
    keys.push([method === 'held-karp' ? 'var(--accent)' : 'var(--orange)', NAMES[method]]);
    legend.replaceChildren(...keys.map(([colour, name]) => {
      const item = document.createElement('span');
      const swatch = document.createElement('i');
      swatch.style.background = colour;
      item.append(swatch, ` ${name}`);
      return item;
    }));
  }

  instanceSelect.addEventListener('change', () => {
    instance = tours.instances.find(i => i.name === instanceSelect.value);
    fillMethods();
    pick();
  });
  methodSelect.addEventListener('change', () => {
    method = methodSelect.value;
    pick();
  });

  instanceSelect.value = instance.name;
  fillMethods();
  pick();
}
