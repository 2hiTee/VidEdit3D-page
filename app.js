'use strict';

const $ = (id) => document.getElementById(id);
const demo = $('full-demo');

document.addEventListener('visibilitychange', () => {
  if (document.hidden) demo.pause();
});

$('copy-citation').addEventListener('click', async () => {
  const citation = $('bibtex').textContent;
  try {
    if (navigator.clipboard && window.isSecureContext) await navigator.clipboard.writeText(citation);
    else {
      const field = document.createElement('textarea'); field.value = citation; field.style.position = 'fixed'; field.style.opacity = '0'; document.body.append(field); field.select();
      const copied = document.execCommand('copy'); field.remove(); if (!copied) throw new Error('Copy unavailable');
    }
    $('copy-citation').textContent = 'Copied ✓';
    $('copy-status').textContent = 'Citation copied to clipboard.';
    setTimeout(() => { $('copy-citation').textContent = 'Copy citation ⧉'; }, 2200);
  } catch {
    $('copy-status').textContent = 'Please select and copy the BibTeX text below.';
    $('copy-citation').textContent = 'Select the text below';
  }
});
