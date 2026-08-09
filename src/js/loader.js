/* ═══════════════════════════════════════════════════════
   SATVA LASER — Loader (simple, quiet fade)
   ═══════════════════════════════════════════════════════ */

export function runLoader(onDone) {
  const loader = document.getElementById('loader');
  const gsapReady = typeof gsap !== 'undefined';
  const reduced = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches;

  const finish = () => {
    if (loader) loader.style.display = 'none';
    document.documentElement.classList.remove('loading');
    onDone();
  };

  if (!loader) {
    document.documentElement.classList.remove('loading');
    onDone();
    return;
  }

  const fill = loader.querySelector('.loader-bar-fill');

  // No GSAP or reduced motion → instant, no fuss.
  if (!gsapReady || reduced) {
    if (fill) fill.style.width = '100%';
    loader.style.transition = 'opacity 0.3s ease';
    loader.style.opacity = '0';
    setTimeout(finish, 320);
    return;
  }

  const tl = gsap.timeline({ onComplete: finish });

  // Mark + wordmark fade up
  tl.fromTo('.loader-mark, .loader-word', { opacity: 0, y: 10 },
    { opacity: 1, y: 0, duration: 0.5, stagger: 0.08, ease: 'power2.out' }, 0);

  // Progress bar fills once
  if (fill) {
    tl.fromTo(fill, { width: '0%' }, { width: '100%', duration: 0.8, ease: 'power1.inOut' }, 0.1);
  }

  // Brief hold, then fade the whole overlay out
  tl.to(loader, { opacity: 0, duration: 0.4, ease: 'power2.in' }, '+=0.15');
}
