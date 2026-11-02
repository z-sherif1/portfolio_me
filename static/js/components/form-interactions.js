/**
 * Accessible Django Form Focus States & Double-Submit Prevention
 */
export function initFormInteractions() {
  const forms = document.querySelectorAll('.contact-form');
  forms.forEach((form) => {
    const inputs = form.querySelectorAll('input, textarea, select');
    inputs.forEach((input) => {
      if (!input.classList.contains('form-control')) {
        input.classList.add('form-control');
      }
      input.addEventListener('input', () => {
        const group = input.closest('.form-group');
        if (group && group.classList.contains('has-error')) {
          group.classList.remove('has-error');
        }
      });
    });

    form.addEventListener('submit', () => {
      const submitBtn = form.querySelector('button[type="submit"]');
      if (submitBtn) {
        submitBtn.disabled = true;
        const label = submitBtn.querySelector('span');
        if (label) label.textContent = 'Sending...';
      }
    });
  });
}