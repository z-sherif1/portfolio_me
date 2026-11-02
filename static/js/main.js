import { initNavigation } from './core/navigation.js';
import { initTheme } from './core/theme.js';
import { initSmoothScrollAndTags } from './components/smooth-scroll.js';
import { initRevealAnimations } from './components/animations.js';
import { initFormInteractions } from './components/form-interactions.js';

document.addEventListener('DOMContentLoaded', () => {
  initNavigation();
  initTheme();
  initSmoothScrollAndTags();
  initRevealAnimations();
  initFormInteractions();
});