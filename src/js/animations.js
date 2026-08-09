/* ═══════════════════════════════════════════════════════
   SATVA LASER — Scroll Animations (subtle & purposeful)
   Fade + small slide-up only. No 3D, parallax, tilt or scrub.
   ═══════════════════════════════════════════════════════ */

export function initScrollAnimations() {
  if (typeof gsap === 'undefined' || typeof ScrollTrigger === 'undefined') return;

  const reduced = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches;
  if (reduced) return; // content is visible by default; skip motion entirely

  // ── Hero entrance (home page) — gentle, once ──
  const heroCopy = document.querySelector('.hero-copy');
  if (heroCopy) {
    gsap.timeline({ defaults: { ease: 'power2.out' } })
      .from('.hero-copy .eyebrow', { opacity: 0, y: 16, duration: 0.6 })
      .from('.hero-copy h1', { opacity: 0, y: 22, duration: 0.7 }, '-=0.35')
      .from('.hero-copy p.lead', { opacity: 0, y: 18, duration: 0.6 }, '-=0.45')
      .from('.hero-ctas > *', { opacity: 0, y: 14, duration: 0.5, stagger: 0.08 }, '-=0.4')
      .from('.stat-card', { opacity: 0, y: 16, duration: 0.5, stagger: 0.08 }, '-=0.35')
      .from('.hero-visual', { opacity: 0, y: 20, duration: 0.7 }, '-=0.6');
  }

  /* Single reveal helper: fade up a little as it enters the viewport. */
  function reveal(selector, { y = 24, duration = 0.7, stagger = 0.09, start = 'top 88%', group = false } = {}) {
    const els = gsap.utils.toArray(selector);
    if (!els.length) return;

    if (group) {
      // Animate the set together (staggered) when the first element enters.
      gsap.set(els, { opacity: 0, y });
      ScrollTrigger.create({
        trigger: els[0], start,
        once: true,
        onEnter() { gsap.to(els, { opacity: 1, y: 0, duration, stagger, ease: 'power2.out' }); }
      });
    } else {
      // Animate each element on its own entrance (staggered within rows).
      els.forEach((el, i) => {
        gsap.set(el, { opacity: 0, y });
        ScrollTrigger.create({
          trigger: el, start,
          once: true,
          onEnter() { gsap.to(el, { opacity: 1, y: 0, duration, delay: (i % 4) * 0.06, ease: 'power2.out' }); }
        });
      });
    }
  }

  // Section headings and hero-band content
  reveal('.section-head, .page-hero-content', { y: 28, duration: 0.75 });

  // Home page blocks
  reveal('.cap-card', { y: 26 });
  reveal('.full-bleed-content', { y: 28, duration: 0.8 });
  reveal('.finish-copy', { group: true, y: 26 });
  reveal('.finish-photos img', { y: 24 });
  reveal('.process-step, .workflow-step', { y: 24, duration: 0.6 });

  // About
  reveal('.about-photo', { y: 26, duration: 0.8 });
  reveal('.about-copy > *', { group: true, y: 22, duration: 0.7, stagger: 0.08 });

  // CTA band
  reveal('.cta-section h2, .cta-section p, .cta-buttons', { group: true, y: 22, duration: 0.7, stagger: 0.1, start: 'top 78%' });

  // Cards across pages
  reveal('.gal-item, .gallery-item', { y: 28 });
  reveal('.product-card', { y: 28 });
  reveal('.service-card', { y: 30, duration: 0.75 });
  reveal('.contact-card', { y: 24 });
  reveal('.material-card', { y: 22 });
  reveal('.timeline-item', { y: 22 });
  reveal('.story-content > *, .story-image', { group: true, y: 24, stagger: 0.08 });
  reveal('.equipment-card', { y: 26 });
  reveal('.footer-brand-large', { y: 26, duration: 0.8, start: 'top 92%' });

  ScrollTrigger.refresh();
}
