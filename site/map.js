/* The site drawn as a tree, from the same manifest the breadcrumb reads:
   the root at the left, Licence and Master as the two trunks, courses as the
   branches, every page a link. A page mounts it with
   <div class="site-map" data-map></div>, which draws the current branch only
   (ancestors, siblings, children) under a "Where this is" label, or with
   data-map="all", which draws every page and no label. With JavaScript off
   the element stays empty; the page's own links carry the structure. */

import { base, currentPath, manifest, trail } from './nav.js';

const ROW = 22, R = 3.5, LABEL_GAP = 7, COL_GAP = 18, PAD = 6;
const SVG = 'http://www.w3.org/2000/svg';

/* Folders between two listed pages (Bachelor/L3/S5/) have no page of their
   own; they are drawn as unlinked group nodes so semesters still read as
   structure rather than every course hanging off the programme. */
function buildTree(pages) {
  const byPath = new Map();
  const node = (path, label, page) => {
    const n = { path, label, page, children: [], depth: 0, parent: null };
    byPath.set(path, n);
    return n;
  };
  const root = node('', pages.find(p => p.path === '').short, true);
  for (const p of pages) {
    if (p.path === '') continue;
    const ancestors = trail(pages, p.path).filter(a => a.path !== p.path);
    let parent = byPath.get(ancestors[ancestors.length - 1].path);
    const between = p.path.slice(parent.path.length).split('/').slice(0, -2);
    if (between.length) {
      const groupPath = parent.path + between.join('/') + '/';
      parent = byPath.get(groupPath) || attach(parent, node(groupPath, between.join(' '), false));
    }
    attach(parent, node(p.path, p.short, true));
  }
  return { root, byPath };
}

function attach(parent, child) {
  child.parent = parent;
  child.depth = parent.depth + 1;
  parent.children.push(child);
  return child;
}

/** The nodes the page shows: all of them, or the current branch only
    (ancestors, siblings, children; a child that is a folder opens too). */
function visible(root, here, all) {
  const keep = new Set();
  if (all) {
    (function walk(n) { keep.add(n); n.children.forEach(walk); })(root);
    return keep;
  }
  for (let n = here; n; n = n.parent) keep.add(n);
  if (here.parent) here.parent.children.forEach(s => keep.add(s));
  (function below(n) {
    for (const c of n.children) { keep.add(c); if (!c.page) below(c); }
  })(here);
  return keep;
}

/* Rows: one per visible leaf, in manifest order; a parent sits level with
   the middle of its children. Columns: one per depth, as wide as its widest
   label, so nothing overlaps whatever the manifest says. */
function layout(root, keep, measure) {
  const colWidth = [];
  let row = 0;
  (function place(n) {
    const kids = n.children.filter(c => keep.has(c));
    if (kids.length) {
      kids.forEach(place);
      n.y = (kids[0].y + kids[kids.length - 1].y) / 2;
    } else {
      n.y = PAD + ROW * (row++ + 0.5);
    }
    n.labelWidth = measure(n.label);
    const w = R + LABEL_GAP + n.labelWidth + COL_GAP;
    colWidth[n.depth] = Math.max(colWidth[n.depth] || 0, w);
  })(root);
  const colX = [];
  colWidth.reduce((x, w, d) => (colX[d] = x + R + 1, x + w), 0);
  return { colX, width: colWidth.reduce((a, b) => a + b, 0), height: PAD * 2 + ROW * row };
}

function svgEl(tag, attrs, text) {
  const e = document.createElementNS(SVG, tag);
  for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v);
  if (text !== undefined) e.textContent = text;
  return e;
}

function draw(mount, tree, here, all) {
  const keep = visible(tree.root, here, all);
  const canvas = document.createElement('canvas').getContext('2d');
  const style = getComputedStyle(mount);
  canvas.font = `600 ${style.fontSize} ${style.fontFamily}`;
  const { colX, width, height } = layout(tree.root, keep, s => canvas.measureText(s).width);

  const svg = svgEl('svg', { width, height, viewBox: `0 0 ${width} ${height}`, role: 'group', 'aria-label': 'Site map' });
  const onPath = new Set();
  for (let n = here; n; n = n.parent) onPath.add(n);

  const edges = [...keep].filter(n => n.parent).sort((a, b) => onPath.has(a) - onPath.has(b));
  for (const n of edges) {
    const x = colX[n.depth], bend = x - 11;
    const px = colX[n.parent.depth] + R + LABEL_GAP + n.parent.labelWidth + 5;
    svg.append(svgEl('path', {
      class: 'edge' + (onPath.has(n) ? ' on' : ''),
      d: `M${px} ${n.parent.y} H${bend} V${n.y} H${x - R}`,
    }));
  }
  for (const n of keep) {
    const x = colX[n.depth];
    const cls = 'node' + (n === here ? ' here' : onPath.has(n) ? ' on' : '') + (n.page ? '' : ' group');
    const g = n.page ? svgEl('a', { class: cls, href: base + n.path }) : svgEl('g', { class: cls });
    g.append(svgEl('circle', { cx: x, cy: n.y, r: R }));
    g.append(svgEl('text', { x: x + R + LABEL_GAP, y: n.y, 'dominant-baseline': 'central' }, n.label));
    svg.append(g);
  }

  if (!all) mount.append(Object.assign(document.createElement('p'), { className: 'map-label', textContent: 'Where this is' }));
  const scroll = document.createElement('div');
  scroll.className = 'map-scroll';
  scroll.append(svg);
  mount.append(scroll);
}

Promise.all([manifest, document.fonts.ready]).then(([m]) => {
  const tree = buildTree(m.pages);
  const crumbs = trail(m.pages, currentPath());
  const here = tree.byPath.get(crumbs[crumbs.length - 1].path);
  for (const mount of document.querySelectorAll('[data-map]')) {
    draw(mount, tree, here, mount.dataset.map === 'all');
  }
}).catch(() => { /* an empty mount is better than a broken page */ });
