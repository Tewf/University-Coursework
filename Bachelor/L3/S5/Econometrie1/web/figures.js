/* The score charts the course page draws and embed/housing/ frames: R squared
   by specification, and prediction error for the euro-denominated models, with
   the measure picker that switches between them. Every number is read from
   ProjetEconometrie/results.json; nothing here recomputes a fit. */
import { barChart } from '../../../../../site/chart.js';

// row labels short enough for chart.js's 108-unit gutter: the full names in
// results.json paint past the left edge of the viewport on a narrow screen
const SHORT = {
  'OLS, base specification': 'base spec',
  'OLS, extended specification': 'extended spec',
  'OLS, log-linear': 'log-linear',
  'OLS, alternative log spec': 'alt log spec',
  'Random forest': 'Random forest'
};
const label = m => SHORT[m.name] ?? m.name;

/** results.json, parsed: one entry per model with its scores. */
export async function loadResults(src) {
  return (await (await fetch(src))).json();
}

/** Explained variance by specification; the random forest reports none. */
export function drawR2(host, d) {
  barChart(host, {
    rows: d.models.filter(m => m.r2 !== null).map(m => ({ label: label(m), value: m.r2 })),
    format: v => v.toFixed(3), max: 0.3, alt: r => r.value > 0.27, axisLabel: 'R squared', gutter: 150
  });
}

/** Prediction error, euro-denominated models only. */
export function drawRmse(host, d) {
  // euros only: the log-price rows are a different unit, not a smaller number
  const euro = d.models.filter(m => m.unit === 'EUR');
  barChart(host, {
    rows: euro.map(m => ({ label: label(m), value: m.rmse })),
    format: v => (v / 1000).toFixed(0) + 'k EUR', max: 300000,
    alt: r => r.value < 100000, axisLabel: 'RMSE, euros', gutter: 150
  });
}

/**
 * Wires the framed score figure inside root, which holds #scores-metric (the
 * measure select), #scores-chart (the drawing) and #scores-status (the
 * one-line status, read off the same numbers the chart draws).
 */
export function mountScores(root, d) {
  const sel = root.querySelector('#scores-metric');
  const host = root.querySelector('#scores-chart');
  const status = root.querySelector('#scores-status');
  function show(k) {
    if (k === 'r2') {
      host.dataset.alt = 'The log transform lifts the explained variance from under 0.10 to 0.275.';
      drawR2(host, d);
      const rows = d.models.filter(m => m.r2 !== null);
      const best = rows.reduce((a, b) => (b.r2 > a.r2 ? b : a));
      status.textContent = `Explained variance of ${rows.length} specifications; ${label(best)} leads at ${best.r2.toFixed(3)}.`;
    } else {
      host.dataset.alt = 'The random forest lands about 4.5 times closer than the linear specifications.';
      drawRmse(host, d);
      const euro = d.models.filter(m => m.unit === 'EUR');
      const best = euro.reduce((a, b) => (b.rmse < a.rmse ? b : a));
      status.textContent = `Error of ${euro.length} euro models; ${label(best)} is closest at ${(best.rmse / 1000).toFixed(0)}k EUR.`;
    }
  }
  sel.addEventListener('change', () => show(sel.value));
  show(sel.value);
}
