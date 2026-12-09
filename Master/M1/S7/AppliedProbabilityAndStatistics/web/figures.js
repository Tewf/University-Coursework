/* The kriging figures the course page and embed/kriging/ share: a scatter
   drawn by hand (equal scales when it carries a diagonal) and the validation
   widget that picks an output. Points come from web/kriging.json, rebuilt by
   web/build.py from the lab's own CSV; nothing here recomputes a fit. */

const NS = 'http://www.w3.org/2000/svg';

/** One decimal for a chart value under a thousand, none above. */
export const fmt = v => v.toLocaleString('en', { maximumFractionDigits: Math.abs(v) >= 1000 ? 0 : 1 });

function el(tag, attrs = {}) {
  const n = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) n.setAttribute(k, v);
  return n;
}

/** Round tick values spanning lo to hi, at most n of them, on 1-2-2.5-5-10 steps. */
function ticks(lo, hi, n = 5) {
  const span = hi - lo, step0 = span / n;
  const mag = Math.pow(10, Math.floor(Math.log10(step0)));
  const step = [1, 2, 2.5, 5, 10].map(m => m * mag).find(s => span / s <= n) || 10 * mag;
  const first = Math.ceil(lo / step) * step, out = [];
  for (let v = first; v <= hi + 1e-9; v += step) out.push(+v.toFixed(6));
  return out;
}

/**
 * Draws a scatter into host, replacing what it held. points: [[x, y], ...];
 * diag draws the equal-scales diagonal; line draws a gold polyline over the
 * points (its points and tip); tip is each point's hover text.
 */
export function scatter(host, points, { xLabel, yLabel, diag = false, line = null, tip = null }) {
  const W = 640, H = 560, mL = 96, mB = 46, mT = 14, mR = 14;
  const xs = points.map(p => p[0]), ys = points.map(p => p[1]);
  const span = vs => { let lo = Math.min(...vs), hi = Math.max(...vs); const p = (hi - lo) * 0.04; return [lo - p, hi + p]; };
  const [xlo, xhi] = diag ? span([...xs, ...ys]) : span(xs);
  const [ylo, yhi] = diag ? [xlo, xhi] : span(ys);
  const x = v => mL + (v - xlo) / (xhi - xlo) * (W - mL - mR);
  const y = v => H - mB - (v - ylo) / (yhi - ylo) * (H - mB - mT);
  const svg = el('svg', { viewBox: `0 0 ${W} ${H}`, role: 'img',
    'aria-label': `${yLabel} against ${xLabel}, ${points.length} points` });
  for (const t of ticks(ylo, yhi, 6)) {
    svg.append(el('line', { x1: mL, x2: W - mR, y1: y(t), y2: y(t), class: 'grid-line' }));
    const label = el('text', { x: mL - 8, y: y(t) + 4, 'text-anchor': 'end', 'dominant-baseline': 'middle' });
    label.textContent = fmt(t);
    svg.append(label);
  }
  for (const t of ticks(xlo, xhi, 6)) {
    svg.append(el('line', { x1: x(t), x2: x(t), y1: mT, y2: H - mB, class: 'grid-line' }));
    const label = el('text', { x: x(t), y: H - mB + 8, 'text-anchor': 'middle', 'dominant-baseline': 'hanging' });
    label.textContent = fmt(t);
    svg.append(label);
  }
  if (diag) svg.append(el('line', { x1: x(xlo), y1: y(xlo), x2: x(xhi), y2: y(xhi), class: 'diag' }));
  if (diag) svg.append(el('line', { x1: x(xlo), y1: y(xlo), x2: x(xhi), y2: y(xhi), class: 'diag' }));
  if (line) {
    svg.append(el('polyline', { class: 'mean-line',
      points: line.points.map(p => `${x(p[0])},${y(p[1])}`).join(' ') }));
    line.points.forEach(p => {
      const c = el('circle', { cx: x(p[0]), cy: y(p[1]), r: 5, class: 'mean-dot' });
      const t = el('title'); t.textContent = line.tip(p); c.append(t);
      svg.append(c);
    });
  }
  const dots = el('g');
  points.forEach(p => {
    const c = el('circle', { cx: x(p[0]), cy: y(p[1]), r: 3.2, class: 'pt' });
    const t = el('title'); t.textContent = tip(p); c.append(t);
    dots.append(c);
  });
  svg.append(dots);
  const xl = el('text', { x: mL, y: H - 10, 'text-anchor': 'start', class: 'val' });
  xl.textContent = xLabel;
  const yl = el('text', { x: mL, y: mT + 2, 'text-anchor': 'start', class: 'val' });
  yl.textContent = yLabel;
  svg.append(xl, yl);
  host.replaceChildren(svg);
}

/**
 * Wires the validation figure inside root, which holds #viz-output (the output
 * select), #viz-score (the one-line status) and #validation (the drawing).
 */
export function mountValidation(root, data) {
  const outSel = root.querySelector('#viz-output');
  const score = root.querySelector('#viz-score');
  const host = root.querySelector('#validation');
  data.outputs.forEach(o => {
    const opt = document.createElement('option');
    opt.value = o.key; opt.textContent = o.label;
    outSel.append(opt);
  });
  function showOutput(key) {
    const o = data.outputs.find(v => v.key === key);
    scatter(host, o.points, {
      xLabel: 'observed', yLabel: 'predicted', diag: true,
      tip: p => `observed ${fmt(p[0])}, predicted ${fmt(p[1])}`
    });
    score.textContent = `R² ${o.r2_display} on 850 held-out runs, RMSE ${o.rmse_display}` +
      `, fitted on ${o.input_labels.join(' and ')}`;
  }
  outSel.addEventListener('change', () => showOutput(outSel.value));
  showOutput(outSel.value);
}
