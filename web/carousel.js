/* The home's carousel: the five embed pages (embed/<name>/), one in view at a
   time. Each slide holds a short paragraph, a link to the project page and the
   project's iframe; only the slide in view and the next one carry a src, so a
   page the reader never reaches is never loaded. It turns by itself every
   4.5 s and holds while the pointer is over it (over a frame included) or
   focus is inside; under reduced motion it turns nothing and slides nothing. */

/** Wires the carousel in root: the track, the buttons, the counter, the turns. */
export function mountCarousel(root) {
  const slides = [...root.querySelectorAll('[data-slide]')];
  const track = root.querySelector('.carousel-track');
  const counter = root.querySelector('.carousel-bar .count');
  const prev = root.querySelector('button[data-prev]');
  const next = root.querySelector('button[data-next]');
  const pause = root.querySelector('button[data-pause]');
  const n = slides.length;
  let index = 0, hovered = false, focused = false, held = false;

  /** Gives slide i its frame, once; the first rule of the lazy load. */
  const ensure = i => {
    const frame = slides[i].querySelector('iframe');
    if (frame && !frame.getAttribute('src')) frame.src = frame.dataset.src;
  };

  function go(i) {
    index = ((i % n) + n) % n;   // it wraps, both ways
    root.dataset.index = index;
    track.style.transform = `translateX(-${index * 100}%)`;
    ensure(index);
    ensure((index + 1) % n);     // the next one loads while it is one step away
    counter.textContent = `${index + 1} / ${n}`;
  }

  // the pointer over a frame still counts: the iframe is inside the carousel
  root.addEventListener('mouseenter', () => { hovered = true; });
  root.addEventListener('mouseleave', () => { hovered = false; });
  root.addEventListener('focusin', () => { focused = true; });
  root.addEventListener('focusout', e => {
    if (!root.contains(e.relatedTarget)) focused = false;
  });
  root.addEventListener('keydown', e => {
    if (e.key === 'ArrowRight') { e.preventDefault(); go(index + 1); }
    else if (e.key === 'ArrowLeft') { e.preventDefault(); go(index - 1); }
  });
  prev.addEventListener('click', () => go(index - 1));
  next.addEventListener('click', () => go(index + 1));
  pause.addEventListener('click', () => {
    held = !held;
    pause.setAttribute('aria-pressed', String(held));
    pause.textContent = held ? 'Play' : 'Pause';
  });

  if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
    setInterval(() => { if (!hovered && !focused && !held) go(index + 1); }, 4500);
  }
  go(0);
}

const root = document.querySelector('[data-carousel]');
if (root) mountCarousel(root);
