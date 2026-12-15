// contact.js — contact form logic.
// No-ops unless #contactForm is present on the page.

import { apiPost, apiConfigured } from './api.js';

export function initContactForm() {
  const form = document.getElementById('contactForm');
  if (!form) return;

  const success = document.getElementById('contactSuccess');

  function showError(id, show) {
    const el = document.getElementById(id);
    if (el) el.classList.toggle('show', show);
  }
  function setInvalid(el, bad) {
    if (!el) return;
    if (bad) el.setAttribute('aria-invalid', 'true');
    else el.removeAttribute('aria-invalid');
  }

  form.addEventListener('submit', async (e) => {
    e.preventDefault();

    const name    = document.getElementById('c-name');
    const email   = document.getElementById('c-email');
    const message = document.getElementById('c-message');
    let valid = true;

    if (!name || !name.value.trim()) {
      showError('c-err-name', true); setInvalid(name, true); valid = false;
    } else {
      showError('c-err-name', false); setInvalid(name, false);
    }

    const emailOk = email && /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email.value.trim());
    if (!emailOk) {
      showError('c-err-email', true); setInvalid(email, true); valid = false;
    } else {
      showError('c-err-email', false); setInvalid(email, false);
    }

    if (!message || !message.value.trim()) {
      showError('c-err-message', true); setInvalid(message, true); valid = false;
    } else {
      showError('c-err-message', false); setInvalid(message, false);
    }

    if (!valid) {
      const firstBad = form.querySelector('[aria-invalid="true"]');
      if (firstBad && firstBad.focus) firstBad.focus();
      return;
    }

    const payload = {
      name:    name.value.trim(),
      email:   email.value.trim(),
      subject: (document.getElementById('c-subject')?.value || '').trim() || null,
      message: message.value.trim(),
    };

    if (apiConfigured()) {
      const result = await apiPost('/api/contact', payload);
      if (!result.ok) {
        console.warn('Contact API failed.', result);
      }
    }

    form.style.display = 'none';
    if (success) success.classList.add('show');
  });
}
