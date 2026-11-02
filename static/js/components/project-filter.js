/**
 * Client-Side Project Filtering Derived Strictly From Rendered Database Technologies
 */
export function initProjectFilter() {
  const grid = document.getElementById('projectsGrid');
  const pillsContainer = document.getElementById('projectFilterPills');
  const statusEl = document.getElementById('projectFilterStatus');
  const emptyState = document.getElementById('filterEmptyState');
  const resetBtn = document.getElementById('resetFilterBtn');

  if (!grid || !pillsContainer) return;

  const cards = Array.from(grid.querySelectorAll('.project-card'));
  if (!cards.length) return;

  // Extract real technologies from rendered cards
  const techCounts = new Map();
  cards.forEach((card) => {
    const raw = card.getAttribute('data-technologies') || '';
    raw
      .split(',')
      .map((t) => t.trim())
      .filter(Boolean)
      .forEach((tech) => {
        const key = tech.toLowerCase();
        if (!techCounts.has(key)) {
          techCounts.set(key, { label: tech, count: 0 });
        }
        techCounts.get(key).count += 1;
      });
  });

  // Render filter buttons for actual technologies present in the database
  Array.from(techCounts.entries())
    .slice(0, 8)
    .forEach(([key, info]) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'filter-btn';
      btn.setAttribute('data-filter', key);
      btn.textContent = info.label.toUpperCase();
      pillsContainer.appendChild(btn);
    });

  const applyFilter = (filterKey) => {
    let visibleCount = 0;
    cards.forEach((card) => {
      const raw = (card.getAttribute('data-technologies') || '')
        .split(',')
        .map((t) => t.trim().toLowerCase());
      const matches = filterKey === 'all' || raw.includes(filterKey);
      card.hidden = !matches;
      if (matches) visibleCount += 1;
    });

    pillsContainer.querySelectorAll('.filter-btn').forEach((btn) => {
      btn.classList.toggle('is-active', btn.getAttribute('data-filter') === filterKey);
    });

    if (statusEl) {
      statusEl.textContent =
        filterKey === 'all'
          ? `Showing all ${cards.length} projects`
          : `Showing ${visibleCount} of ${cards.length} projects`;
    }

    if (emptyState) {
      emptyState.hidden = visibleCount > 0;
    }
  };

  pillsContainer.addEventListener('click', (event) => {
    const btn = event.target.closest('.filter-btn');
    if (!btn) return;
    applyFilter(btn.getAttribute('data-filter'));
  });

  if (resetBtn) {
    resetBtn.addEventListener('click', () => applyFilter('all'));
  }
}