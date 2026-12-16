// donate.js — donation form logic.
// Handles URL param prefill (from Buy a Brick links), preset amounts,
// validation, submit and success state.

import { apiPost, apiConfigured } from './api.js';

export function initDonateForm() {
  const form = document.getElementById('donateForm');
  if (!form) return;

  const success = document.getElementById('donateSuccess');
  const refEl   = document.getElementById('donateRef');
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------- URL param prefill ----------
  // Buy a Brick tier links: /invest.html?amount=5000&designation=brick
  const params = new URLSearchParams(window.location.search);
  const urlAmount = params.get('amount');
  const urlDesignation = params.get('designation');

  if (urlAmount) {
    const amountInput = document.getElementById('d-amount');
    if (amountInput) {
      amountInput.value = urlAmount;
      document.querySelectorAll('.preset').forEach(b => {
        if (b.dataset.amount === urlAmount) {
          b.setAttribute('aria-pressed', 'true');
        }
      });
    }
  }
  if (urlDesignation) {
    const designation = document.getElementById('d-designation');
    if (designation) designation.value = urlDesignation;
  }

  // ---------- Preset amount buttons ----------
  document.querySelectorAll('.preset').forEach(btn => {
    btn.addEventListener('click', () => {
      const amountInput = document.getElementById('d-amount');
      if (!amountInput) return;
      amountInput.value = btn.dataset.amount;
      document.querySelectorAll('.preset').forEach(b => {
        b.setAttribute('aria-pressed', b === btn ? 'true' : 'false');
      });
    });
  });

  // ---------- Buy a Brick tier links prefill designation + amount ----------
  document.querySelectorAll('.brick-select').forEach(link => {
    link.addEventListener('click', () => {
      const amt = link.dataset.amount;
      if (!amt) return;
      const amountInput = document.getElementById('d-amount');
      const designation = document.getElementById('d-designation');
      if (amountInput) amountInput.value = amt;
      if (designation) designation.value = 'brick';
    });
  });

  // ---------- Validation helpers ----------
  function showError(id, show) {
    const el = document.getElementById(id);
    if (el) el.classList.toggle('show', show);
  }
  function setInvalid(el, bad) {
    if (!el) return;
    if (bad) el.setAttribute('aria-invalid', 'true');
    else el.removeAttribute('aria-invalid');
  }

  // ---------- Submit ----------
  form.addEventListener('submit', async (e) => {
    e.preventDefault();

    const name    = document.getElementById('d-name');
    const email   = document.getElementById('d-email');
    const amount  = document.getElementById('d-amount');
    const consent = document.getElementById('d-consent');
    let valid = true;

    if (!name || !name.value.trim()) {
      showError('err-name', true); setInvalid(name, true); valid = false;
    } else {
      showError('err-name', false); setInvalid(name, false);
    }

    const emailOk = email && /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email.value.trim());
    if (!emailOk) {
      showError('err-email', true); setInvalid(email, true); valid = false;
    } else {
      showError('err-email', false); setInvalid(email, false);
    }

    if (!amount || !amount.value || Number(amount.value) < 1000) {
      showError('err-amount', true); setInvalid(amount, true); valid = false;
    } else {
      showError('err-amount', false); setInvalid(amount, false);
    }

    if (!consent || !consent.checked) {
      showError('err-consent', true); valid = false;
    } else {
      showError('err-consent', false);
    }

    if (!valid) {
      const firstBad = form.querySelector('[aria-invalid="true"]') || consent;
      if (firstBad && firstBad.focus) firstBad.focus();
      return;
    }

    // ---------- Payload ----------
    const freqEl = form.querySelector('input[name="freq"]:checked');
    const payload = {
      name:        name.value.trim(),
      email:       email.value.trim(),
      phone:       (document.getElementById('d-phone')?.value || '').trim() || null,
      amount:      Number(amount.value),
      frequency:   freqEl ? freqEl.value : 'once',
      designation: document.getElementById('d-designation')?.value || 'general',
      method:      document.getElementById('d-method')?.value || 'mpesa',
      message:     (document.getElementById('d-message')?.value || '').trim() || null,
      consent:     true,
    };

    // ---------- Try API, fall back to local reference ----------
    let reference = '';

    if (apiConfigured()) {
      const result = await apiPost('/api/donations', payload);
      if (result.ok && result.data?.reference) {
        reference = result.data.reference;
      } else {
        console.warn('Donation API failed — falling back to local reference.', result);
      }
    }

    if (!reference) {
      reference = 'UoT-' + new Date().getFullYear() + '-' +
        Math.random().toString(36).slice(2, 6).toUpperCase();
    }

    if (refEl) refEl.textContent = reference;
    form.style.display = 'none';
    if (success) {
      success.classList.add('show');
      success.scrollIntoView({
        behavior: reduced ? 'auto' : 'smooth',
        block: 'center',
      });
    }
  });
}
