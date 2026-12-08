/* SVG charts, drawn by hand. No library, no build step, no CDN.
   Colours are read as CSS custom properties so the charts follow the
   light/dark theme without a second palette living in JavaScript. */

const NS = 'http://www.w3.org/2000/svg';

/** One CSV line into its cells; a quoted cell may hold commas, and "" inside it is one quote. */
function splitCsvLine(line) {
  const cells = [];
  let cell = '', quoted = false;
  for (let i = 0; i < line.length; i++) {
    const ch = line[i];
    if (quoted) {
      if (ch === '"' && line[i + 1] === '"') { cell += '"'; i++; }
      else if (ch === '"') quoted = false;
      else cell += ch;
    } else if (ch === '"') quoted = true;
    else if (ch === ',') { cells.push(cell); cell = ''; }
    else cell += ch;
  }
  cells.push(cell);
  return cells;
}

export function parseCsv(text) {
  const [head, ...lines] = text.trim().split(/\r?\n/);
  const keys = splitCsvLine(head);
  return lines.filter(Boolean).map(line => {
    const cells = splitCsvLine(line);
    const row = {};
    keys.forEach((k, i) => {
      const raw = cells[i];
      const n = Number(raw);
      row[k] = raw !== '' && !Number.isNaN(n) ? n : raw;
    });
    return row;
  });
}

function svg(tag, attrs = {}) {
  const n = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) n.setAttribute(k, v);
  return n;
}

/** Puts a chart in its host; the host's data-alt, one sentence giving the chart's message, becomes its alt text. */
function mount(host, s) {
  if (host.dataset.alt) s.setAttribute('aria-label', host.dataset.alt);
  host.replaceChildren(s);
}

function frame(width, height) {
  const s = svg('svg', {
    viewBox: `0 0 ${width} ${height}`,
    role: 'img',
    preserveAspectRatio: 'xMidYMid meet'
  });
  return s;
}

/** Six-step ramp defined in style.css, so dark mode is handled once. */
export function rampColour(t) {
  const step = Math.max(0, Math.min(5, Math.round(t * 5)));
  return `var(--ramp-${step})`;
}

/**
 * Horizontal bars with optional standard-error whiskers.
 * rows: [{ label, value, err? }]; gutter is the room left of the bars for the labels.
 */
export function barChart(host, { rows, format = v => v, max = null, alt = null, axisLabel = '', gutter = 108 }) {
  const rowH = 34, padT = 8, padB = axisLabel ? 30 : 12;
  const right = 76, width = 640;
  const height = padT + rows.length * rowH + padB;
  const top = max ?? Math.max(...rows.map(r => r.value + (r.err || 0)));
  const plot = width - gutter - right;
  const x = v => gutter + (v / top) * plot;

  const s = frame(width, height);
  s.append(svg('line', {
    x1: gutter, x2: gutter, y1: padT, y2: padT + rows.length * rowH, class: 'grid-line'
  }));

  rows.forEach((r, i) => {
    const cy = padT + i * rowH + rowH / 2;
    const label = svg('text', { x: gutter - 10, y: cy + 4, 'text-anchor': 'end' });
    label.textContent = r.label;
    s.append(label);

    const bar = svg('rect', {
      x: gutter, y: cy - 9, width: Math.max(1, x(r.value) - gutter), height: 18, rx: 2,
      class: alt && alt(r) ? 'bar alt' : 'bar'
    });
    s.append(bar);

    if (r.err) {
      const a = x(r.value - r.err), b = x(r.value + r.err);
      s.append(svg('line', { x1: a, x2: b, y1: cy, y2: cy, class: 'err' }));
      s.append(svg('line', { x1: a, x2: a, y1: cy - 5, y2: cy + 5, class: 'err' }));
      s.append(svg('line', { x1: b, x2: b, y1: cy - 5, y2: cy + 5, class: 'err' }));
    }

    const val = svg('text', { x: x(r.value + (r.err || 0)) + 8, y: cy + 4, class: 'val' });
    val.textContent = format(r.value);
    s.append(val);
  });

  if (axisLabel) {
    const t = svg('text', { x: gutter, y: height - 8 });
    t.textContent = axisLabel;
    s.append(t);
  }

  mount(host, s);
  return s;
}

/**
 * Square matrix heatmap with row and column labels.
 * get(rowLabel, colLabel) returns a number, or null for the diagonal.
 */
export function matrixChart(host, { labels, colLabels = labels, get, format = v => v, note = '' }) {
  const cell = 62, gutter = 96, padT = 30, width = gutter + labels.length * cell + 8;
  const height = padT + labels.length * cell + (note ? 26 : 8);
  const s = frame(width, height);
  // this viewBox is much narrower than the bar charts', so left to stretch to
  // the column width it would magnify the labels until they collide
  s.setAttribute('class', 'matrix');

  const values = [];
  labels.forEach(r => labels.forEach(c => {
    const v = get(r, c);
    if (v !== null && v !== undefined) values.push(v);
  }));
  const top = Math.max(...values, 1);

  colLabels.forEach((c, j) => {
    const t = svg('text', { x: gutter + j * cell + cell / 2, y: padT - 10, 'text-anchor': 'middle' });
    t.textContent = c;
    s.append(t);
  });

  labels.forEach((r, i) => {
    const t = svg('text', { x: gutter - 10, y: padT + i * cell + cell / 2 + 4, 'text-anchor': 'end' });
    t.textContent = r;
    s.append(t);

    labels.forEach((c, j) => {
      const v = get(r, c);
      const x = gutter + j * cell, y = padT + i * cell;
      if (v === null || v === undefined) {
        s.append(svg('rect', { x: x + 1, y: y + 1, width: cell - 2, height: cell - 2, rx: 2, fill: 'var(--sunken)' }));
        return;
      }
      s.append(svg('rect', {
        x: x + 1, y: y + 1, width: cell - 2, height: cell - 2, rx: 2, fill: rampColour(v / top)
      }));
      const t2 = svg('text', {
        x: x + cell / 2, y: y + cell / 2 + 4, 'text-anchor': 'middle', class: 'val',
        fill: v / top > 0.62 ? 'var(--paper)' : 'var(--ink)'
      });
      t2.textContent = format(v);
      s.append(t2);
    });
  });

  if (note) {
    const t = svg('text', { x: 0, y: height - 8 });
    t.textContent = note;
    s.append(t);
  }

  mount(host, s);
  return s;
}

/**
 * Grouped bars: one cluster per entity, one bar per metric.
 * rows: [{ label, values: {metric: number} }]
 */
export function groupedBars(host, { rows, metrics, format = v => v.toFixed(3), domain = [0, 1] }) {
  const clusterW = 132, barGap = 3, padT = 12, padB = 46, axis = 40, width = axis + rows.length * clusterW + 10;
  const height = 220;
  const barW = (clusterW - 22) / metrics.length - barGap;
  const [lo, hi] = domain;
  const y = v => padT + (1 - (v - lo) / (hi - lo)) * (height - padT - padB);

  const s = frame(width, height);

  for (let g = 0; g <= 4; g++) {
    const v = lo + (hi - lo) * g / 4;
    s.append(svg('line', { x1: axis, x2: width - 6, y1: y(v), y2: y(v), class: 'grid-line' }));
    const t = svg('text', { x: axis - 8, y: y(v) + 4, 'text-anchor': 'end' });
    t.textContent = v.toFixed(2);
    s.append(t);
  }

  rows.forEach((row, i) => {
    const x0 = axis + i * clusterW + 11;
    metrics.forEach((m, j) => {
      const v = row.values[m.key];
      if (v === undefined) return;
      const x = x0 + j * (barW + barGap);
      const rect = svg('rect', {
        x, y: y(v), width: barW, height: Math.max(1, y(lo) - y(v)), rx: 2,
        fill: rampColour(0.25 + 0.7 * (j / Math.max(1, metrics.length - 1)))
      });
      const title = svg('title');
      title.textContent = `${row.label} · ${m.label}: ${format(v)}`;
      rect.append(title);
      s.append(rect);
    });
    const t = svg('text', { x: x0 + (clusterW - 22) / 2, y: height - padB + 18, 'text-anchor': 'middle', class: 'val' });
    t.textContent = row.label;
    s.append(t);
  });

  metrics.forEach((m, j) => {
    const x = axis + 4 + j * 96;
    s.append(svg('rect', { x, y: height - 18, width: 10, height: 10, rx: 2,
      fill: rampColour(0.25 + 0.7 * (j / Math.max(1, metrics.length - 1))) }));
    const t = svg('text', { x: x + 15, y: height - 9 });
    t.textContent = m.label;
    s.append(t);
  });

  mount(host, s);
  return s;
}

/**
 * Lines on shared axes, linear or logarithmic, each series named at its last point.
 * series: [{ label, points: [[x, y], ...], tone? }], tone 'accent' | 'orange' | 'muted' (default).
 * Ticks are drawn where given, or at each power of ten on a log axis.
 * Every point carries a <title>, so hovering a marker reads its exact value.
 */
export function lineChart(host, { series, logX = false, logY = false, xLabel = '', yLabel = '',
                                  formatX = v => v, formatY = v => v, xTicks = null, yTicks = null,
                                  yMin = null }) {
  const width = 640, height = 360, padL = 70, padR = 150, padT = 34, padB = 46;
  const all = series.flatMap(s => s.points);
  const xs = all.map(p => p[0]), ys = all.map(p => p[1]);
  const tx = v => (logX ? Math.log10(v) : v), ty = v => (logY ? Math.log10(v) : v);
  const [x0, x1] = [Math.min(...xs.map(tx)), Math.max(...xs.map(tx))];
  // yMin widens the domain down to it, so a linear axis can start at zero
  const [y0, y1] = [Math.min(...ys.map(ty), ...(yMin === null ? [] : [ty(yMin)])), Math.max(...ys.map(ty))];
  const x = v => padL + ((tx(v) - x0) / (x1 - x0 || 1)) * (width - padL - padR);
  const y = v => padT + (1 - (ty(v) - y0) / (y1 - y0 || 1)) * (height - padT - padB);
  const decades = (lo, hi) => {
    const out = [];
    for (let e = Math.ceil(lo); e <= Math.floor(hi); e++) out.push(10 ** e);
    return out;
  };

  const s = frame(width, height);
  s.setAttribute('class', 'line-chart');
  (yTicks ?? (logY ? decades(y0, y1) : [])).forEach(v => {
    s.append(svg('line', { x1: padL, x2: width - padR, y1: y(v), y2: y(v), class: 'grid-line' }));
    const t = svg('text', { x: padL - 8, y: y(v) + 4, 'text-anchor': 'end' });
    t.textContent = formatY(v);
    s.append(t);
  });
  (xTicks ?? (logX ? decades(x0, x1) : [])).forEach(v => {
    const t = svg('text', { x: x(v), y: height - padB + 20, 'text-anchor': 'middle' });
    t.textContent = formatX(v);
    s.append(t);
  });
  s.append(svg('line', { x1: padL, x2: width - padR, y1: height - padB, y2: height - padB, class: 'grid-line' }));
  if (xLabel) {
    const t = svg('text', { x: padL, y: height - 6 });
    t.textContent = xLabel;
    s.append(t);
  }
  if (yLabel) {
    const t = svg('text', { x: 0, y: 14 });
    t.textContent = yLabel;
    s.append(t);
  }

  // muted series first, so the highlighted ones are drawn over them
  const order = [...series].sort((a, b) => (a.tone && a.tone !== 'muted' ? 1 : 0) - (b.tone && b.tone !== 'muted' ? 1 : 0));
  const ends = [];
  order.forEach(sr => {
    const tone = sr.tone || 'muted';
    const pts = [...sr.points].sort((a, b) => a[0] - b[0]);
    s.append(svg('polyline', { points: pts.map(p => `${x(p[0])},${y(p[1])}`).join(' '), class: `series ${tone}` }));
    pts.forEach(p => {
      const dot = svg('circle', { cx: x(p[0]), cy: y(p[1]), r: 4, class: `dot ${tone}` });
      const title = svg('title');
      title.textContent = `${sr.label}: ${formatY(p[1])} at ${formatX(p[0])}`;
      dot.append(title);
      s.append(dot);
    });
    const last = pts[pts.length - 1];
    ends.push({ label: sr.label, tone, x: x(last[0]), y: y(last[1]) });
  });

  // labels at the line ends, nudged apart so none overlaps the next
  ends.sort((a, b) => a.y - b.y);
  for (let i = 1; i < ends.length; i++) {
    if (ends[i].y - ends[i - 1].y < 18) ends[i].y = ends[i - 1].y + 18;
  }
  ends.forEach(e => {
    const t = svg('text', { x: e.x + 10, y: e.y + 4, class: e.tone === 'muted' ? '' : 'val' });
    t.textContent = e.label;
    s.append(t);
  });

  mount(host, s);
  return s;
}

/**
 * Two values per row on one axis through zero, joined by a line: a change measured two ways.
 * rows: [{ label, a, b }]; names: [name of a, name of b], a drawn in orange, b in the accent.
 */
export function dumbbellChart(host, { rows, names, format = v => v, axisLabel = '' }) {
  const rowH = 26, padT = 34, padB = axisLabel ? 34 : 12, gutter = 140, right = 20, width = 640;
  const height = padT + rows.length * rowH + padB;
  const values = rows.flatMap(r => [r.a, r.b]);
  const lo = Math.min(0, ...values), hi = Math.max(0, ...values);
  const x = v => gutter + ((v - lo) / (hi - lo || 1)) * (width - gutter - right);
  const s = frame(width, height);
  s.setAttribute('class', 'line-chart');

  s.append(svg('line', { x1: x(0), x2: x(0), y1: padT - 6, y2: padT + rows.length * rowH, class: 'grid-line' }));
  // a monospace character is about 0.6 of the 18px font, so the second key starts after the first
  names.forEach((name, i) => {
    const cx = i === 0 ? gutter : gutter + 18 + names[0].length * 11 + 30;
    s.append(svg('circle', { cx: cx + 6, cy: 12, r: 6, class: i === 0 ? 'dot orange' : 'dot accent' }));
    const t = svg('text', { x: cx + 18, y: 17 });
    t.textContent = name;
    s.append(t);
  });
  rows.forEach((r, i) => {
    const cy = padT + i * rowH + rowH / 2;
    const label = svg('text', { x: gutter - 10, y: cy + 5, 'text-anchor': 'end' });
    label.textContent = r.label;
    s.append(label);
    s.append(svg('line', { x1: x(r.a), x2: x(r.b), y1: cy, y2: cy, class: 'grid-line' }));
    [['a', 'orange', names[0]], ['b', 'accent', names[1]]].forEach(([key, tone, name]) => {
      const dot = svg('circle', { cx: x(r[key]), cy, r: 6, class: `dot ${tone}` });
      const title = svg('title');
      title.textContent = `${r.label}, ${name}: ${format(r[key])}`;
      dot.append(title);
      s.append(dot);
    });
  });
  if (axisLabel) {
    const t = svg('text', { x: gutter, y: height - 8 });
    t.textContent = axisLabel;
    s.append(t);
  }
  mount(host, s);
  return s;
}
