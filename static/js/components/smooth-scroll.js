/**
 * Smooth Anchor Scrolling & Comma-Separated Tech Tag Formatter
 */
export function initSmoothScrollAndTags() {
  // Format comma-delimited Project.technologies strings into discrete badges
  document.querySelectorAll('[data-tech-raw]').forEach((container) => {
    const raw = container.getAttribute('data-tech-raw') || '';
    if (raw.includes(',')) {
      const parts = raw
        .split(',')
        .map((item) => item.trim())
        .filter(Boolean);
      if (parts.length > 1) {
        container.innerHTML = '';
        parts.forEach((tech) => {
          const span = document.createElement('span');
          span.className = 'tech-tag';
          span.textContent = tech;
          container.appendChild(span);
        });
      }
    }
  });

  // Smooth scroll for same-page hash links
  document.querySelectorAll('a[href*="#"]').forEach((anchor) => {
    anchor.addEventListener('click', (event) => {
      const url = new URL(anchor.href, window.location.origin);
      if (url.pathname === window.location.pathname && url.hash) {
        const target = document.querySelector(url.hash);
        if (target) {
          event.preventDefault();
          target.scrollIntoView({ behavior: 'smooth', block: 'start' });
          history.pushState(null, '', url.hash);
        }
      }
    });
  });
}