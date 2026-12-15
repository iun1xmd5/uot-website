// main.js — entry point. Imported by base.html on every page.
// Each init function is a no-op if its target element is not on the page,
// so it is safe to import everything on every page.

import { initNav }         from './nav.js';
import { initReveal }      from './reveal.js';
import { initDonateForm }  from './donate.js';
import { initContactForm } from './contact.js';

initNav();
initReveal();
initDonateForm();     // no-op unless #donateForm exists
initContactForm();    // no-op unless #contactForm exists

// ---------- Draft banner dismiss ----------
(function initDraftBanner() {
  const banner = document.getElementById('draftBanner');
  const close  = document.getElementById('draftClose');
  if (!banner) return;

  try {
    if (sessionStorage.getItem('uot_draft_closed') === '1') {
      banner.style.display = 'none';
    }
  } catch (e) {
    // sessionStorage blocked — banner stays visible, fine
  }

  if (close) {
    close.addEventListener('click', () => {
      banner.style.display = 'none';
      try { sessionStorage.setItem('uot_draft_closed', '1'); } catch (e) {}
    });
  }
})();
