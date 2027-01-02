// Plays a project video in a large player over the page. Any link with
// data-video="<mp4 url>" opens it; Esc, the close button or a click outside closes it.
// An optional data-video-de="<mp4 url>" is played instead while the page is in German.
(() => {
  const d = document.createElement('dialog');
  if (!d.showModal) return; // very old browsers just follow the link to the video
  d.className = 'video-modal';
  d.innerHTML = '<button class="video-modal-close" type="button" aria-label="Close video"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button><video controls playsinline preload="none"></video>';
  document.body.appendChild(d);
  const v = d.querySelector('video');
  const close = () => d.close();
  d.addEventListener('close', () => { v.pause(); v.removeAttribute('src'); v.load(); });
  d.querySelector('.video-modal-close').addEventListener('click', close);
  d.addEventListener('click', e => { if (e.target === d) close(); });
  document.addEventListener('click', e => {
    const a = e.target.closest('a[data-video]');
    if (!a) return;
    e.preventDefault();
    e.stopPropagation();
    d.setAttribute('aria-label', (a.dataset.videoTitle || 'Project') + ' video');
    const de = document.documentElement.lang === 'de' && a.dataset.videoDe;
    v.src = de || a.dataset.video;
    d.showModal();
    v.play().catch(() => {});
  }, true);
})();
