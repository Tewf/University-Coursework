/* The resolution figures the course page and embed/logic/ share: the chart of
   resolvents each strategy produces before an answer, per goal, at a knowledge
   base size the reader picks. Everything is read from results/resolution.csv,
   written by results/build_data.py; nothing here recomputes a number. */
import { barChart, parseCsv } from '../../../../site/chart.js';

const int = v => v.toLocaleString('en');
const GOALS = { provable: 'true', refutation: 'false', unprovable: 'unknown' };
const NAMES = { naive: 'naive', sos: 'set of support', unit: 'unit' };

/** The parsed rows of resolution.csv, its numbers as numbers. */
export async function loadResolution(src) {
  return parseCsv(await (await fetch(src)).text())
    .map(r => ({ ...r, n: +r.n, clauses: +r.clauses, resolvents: +r.resolvents }));
}

/** The three headline cells of the course page, read off the same rows. */
export function fillResolutionStats(host, rows) {
  const ns = [...new Set(rows.map(r => r.n))];
  const largest = Math.max(...ns);
  const cap = Math.max(...rows.map(r => r.resolvents));
  const at = rows.filter(r => r.n === largest);
  const unit = at.filter(r => r.strategy === 'unit');
  const others = at.filter(r => r.strategy !== 'unit');
  const saturated = unit.find(r => r.outcome === 'saturated');
  const stats = [
    [int(Math.max(...unit.map(r => r.resolvents))), `resolvents at most for unit resolution to answer each goal, on ${largest} entities (${int(at[0].clauses)} clauses)`, 'resolution.csv'],
    [`${others.filter(r => r.outcome === 'cap').length} of ${others.length}`, `runs of the two other strategies stopped at ${int(cap)} resolvents with no answer`, 'resolution.csv'],
    [int(saturated.resolvents), 'resolvents for unit resolution to saturate on the goal that does not follow: a proof that it does not', 'resolution.csv']
  ];
  host.replaceChildren(...stats.map(([v, k, src]) => {
    const d = document.createElement('div');
    d.className = 'stat';
    for (const [cls, text] of [['v', v], ['k', k], ['src', src]]) {
      const e = document.createElement('span');
      e.className = cls;
      e.textContent = text;
      d.append(e);
    }
    return d;
  }));
}

/**
 * Wires the chart inside root, which holds #res-n (one button per knowledge
 * base size), #res-chart (the drawing) and #res-status (the one-line status).
 */
export function mountResolutionChart(root, rows) {
  const cap = Math.max(...rows.map(r => r.resolvents));
  const buttons = root.querySelector('#res-n');
  const chart = root.querySelector('#res-chart');
  const status = root.querySelector('#res-status');
  function show(n) {
    [...buttons.children].forEach(b => b.setAttribute('aria-pressed', String(+b.dataset.n === n)));
    const these = rows.filter(r => r.n === n);
    barChart(chart, {
      rows: these.map(r => ({ label: `${GOALS[r.goal]}, ${NAMES[r.strategy]}`, value: r.resolvents, unit: r.strategy === 'unit' })),
      max: cap * 1.6, gutter: 262, alt: r => r.unit, axisLabel: 'resolvents',
      format: v => v === cap ? `${int(v)}, stopped` : int(v)
    });
    status.textContent = `${n} entities, ${int(these[0].clauses)} clauses`;
  }
  [...new Set(rows.map(r => r.n))].forEach(n => {
    const b = document.createElement('button');
    b.dataset.n = n;
    b.textContent = `${n} entities`;
    b.addEventListener('click', () => show(n));
    buttons.append(b);
  });
  show(Math.max(...rows.map(r => r.n)));
}
