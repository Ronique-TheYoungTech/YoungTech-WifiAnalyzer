/* =========================================================
   Alpha & Omega — App JavaScript
   ========================================================= */

/* ── Toast Notification ────────────────────────────────── */
function showToast(message, icon = 'fa-circle-check') {
  let toast = document.getElementById('aoToast');
  if (!toast) {
    toast = document.createElement('div');
    toast.id = 'aoToast';
    toast.className = 'toast';
    document.body.appendChild(toast);
  }
  toast.innerHTML = `<i class="fas ${icon}"></i> ${message}`;
  toast.classList.add('show');
  setTimeout(() => toast.classList.remove('show'), 3000);
}

/* ── Save / Like / Share ───────────────────────────────── */
function saveVideo(videoId) {
  const saved = JSON.parse(localStorage.getItem('ao_saved') || '[]');
  if (!saved.includes(videoId)) {
    saved.push(videoId);
    localStorage.setItem('ao_saved', JSON.stringify(saved));
    showToast('Video saved to your library', 'fa-bookmark');
  } else {
    showToast('Already in your library', 'fa-circle-info');
  }
}

function likeVideo(videoId) {
  showToast('God bless you! 🙏', 'fa-hands-praying');
}

function shareVideo(videoId) {
  const url = window.location.href;
  if (navigator.share) {
    navigator.share({
      title: document.title,
      url: url,
    }).catch(() => {});
  } else if (navigator.clipboard) {
    navigator.clipboard.writeText(url).then(() => {
      showToast('Link copied to clipboard', 'fa-link');
    });
  } else {
    showToast('Copy the URL from your address bar to share', 'fa-share');
  }
}

/* ── Hero Slider ───────────────────────────────────────── */
(function initHeroSlider() {
  const slides = document.querySelectorAll('.hero-slide');
  const dots   = document.querySelectorAll('.hero-dots .dot');
  const prev   = document.getElementById('heroPrev');
  const next   = document.getElementById('heroNext');

  if (!slides.length) return;

  let current = 0;
  let timer;

  function goTo(idx) {
    slides[current].classList.remove('active');
    dots[current]?.classList.remove('active');
    current = (idx + slides.length) % slides.length;
    slides[current].classList.add('active');
    dots[current]?.classList.add('active');
  }

  function startAuto() {
    timer = setInterval(() => goTo(current + 1), 6000);
  }

  function resetAuto() {
    clearInterval(timer);
    startAuto();
  }

  prev?.addEventListener('click', () => { goTo(current - 1); resetAuto(); });
  next?.addEventListener('click', () => { goTo(current + 1); resetAuto(); });

  dots.forEach(dot => {
    dot.addEventListener('click', () => {
      goTo(Number(dot.dataset.slide));
      resetAuto();
    });
  });

  // Keyboard
  document.addEventListener('keydown', e => {
    if (e.key === 'ArrowLeft') { goTo(current - 1); resetAuto(); }
    if (e.key === 'ArrowRight') { goTo(current + 1); resetAuto(); }
  });

  // Touch swipe
  let touchStart = 0;
  document.querySelector('.hero')?.addEventListener('touchstart', e => {
    touchStart = e.changedTouches[0].clientX;
  }, { passive: true });

  document.querySelector('.hero')?.addEventListener('touchend', e => {
    const diff = touchStart - e.changedTouches[0].clientX;
    if (Math.abs(diff) > 40) { goTo(current + (diff > 0 ? 1 : -1)); resetAuto(); }
  }, { passive: true });

  startAuto();
})();

/* ── Mobile Nav ────────────────────────────────────────── */
(function initMobileNav() {
  const toggle = document.getElementById('navToggle');
  const links  = document.querySelector('.nav-links');
  if (!toggle || !links) return;

  toggle.addEventListener('click', () => {
    const open = links.style.display === 'flex';
    links.style.display = open ? 'none' : 'flex';
    links.style.flexDirection = 'column';
    links.style.position = 'absolute';
    links.style.top = '100%';
    links.style.right = '1rem';
    links.style.background = 'var(--purple-dark)';
    links.style.padding = '1rem';
    links.style.borderRadius = 'var(--radius)';
    links.style.boxShadow = 'var(--shadow)';
    links.style.border = '1px solid rgba(255,255,255,0.1)';
    if (open) links.removeAttribute('style');
  });
})();

/* ── Drag & Drop Upload Zone ───────────────────────────── */
(function initDropZone() {
  const zone    = document.getElementById('dropZone');
  const fileIn  = document.getElementById('videoFile');
  const preview = document.getElementById('filePreview');
  const nameEl  = document.getElementById('fileName');

  if (!zone) return;

  zone.addEventListener('click', () => fileIn.click());

  ['dragenter', 'dragover'].forEach(ev => {
    zone.addEventListener(ev, e => {
      e.preventDefault();
      zone.classList.add('drag-over');
    });
  });

  ['dragleave', 'drop'].forEach(ev => {
    zone.addEventListener(ev, e => {
      e.preventDefault();
      zone.classList.remove('drag-over');
    });
  });

  zone.addEventListener('drop', e => {
    const file = e.dataTransfer.files[0];
    if (file) setFile(file);
  });

  fileIn?.addEventListener('change', e => {
    const file = e.target.files[0];
    if (file) setFile(file);
  });

  function setFile(file) {
    if (nameEl) nameEl.textContent = file.name;
    if (preview) preview.style.display = 'flex';
    if (zone)    zone.style.display    = 'none';
  }
})();

/* ── Clear uploaded file ───────────────────────────────── */
function clearFile() {
  const zone    = document.getElementById('dropZone');
  const preview = document.getElementById('filePreview');
  const fileIn  = document.getElementById('videoFile');
  if (zone)    zone.style.display    = 'block';
  if (preview) preview.style.display = 'none';
  if (fileIn)  fileIn.value          = '';
}

/* ── Fake Upload Handler ───────────────────────────────── */
function handleUpload(e) {
  e.preventDefault();
  const form    = document.getElementById('uploadForm');
  const prog    = document.getElementById('uploadProgress');
  const bar     = document.getElementById('progressBar');
  const progTxt = document.getElementById('progressText');
  const success = document.getElementById('uploadSuccess');

  if (!form) return;

  form.style.display    = 'none';
  prog.style.display    = 'block';

  let pct = 0;
  const interval = setInterval(() => {
    pct += Math.random() * 12;
    if (pct > 100) pct = 100;
    bar.style.width     = pct + '%';
    progTxt.textContent = pct < 100 ? `Uploading… ${Math.round(pct)}%` : 'Processing…';

    if (pct === 100) {
      clearInterval(interval);
      setTimeout(() => {
        prog.style.display    = 'none';
        success.style.display = 'block';
      }, 1200);
    }
  }, 300);
}

/* ── Reset upload form ─────────────────────────────────── */
function resetUpload() {
  const form    = document.getElementById('uploadForm');
  const success = document.getElementById('uploadSuccess');
  if (form)    { form.style.display    = 'block'; form.reset(); }
  if (success) success.style.display   = 'none';
  clearFile();
}

/* ── Category filter buttons ───────────────────────────── */
(function initFilterBtns() {
  const btns = document.querySelectorAll('.filter-btn');
  btns.forEach(btn => {
    btn.addEventListener('click', () => {
      btns.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      // In a real app, re-sort the video grid here.
      showToast(`Sorted by: ${btn.textContent}`, 'fa-sort');
    });
  });
})();

/* ── Lazy image fade-in ────────────────────────────────── */
(function initLazyImages() {
  const imgs = document.querySelectorAll('img[loading="lazy"]');
  imgs.forEach(img => {
    img.style.opacity = '0';
    img.style.transition = 'opacity 0.4s ease';
    if (img.complete) {
      img.style.opacity = '1';
    } else {
      img.addEventListener('load', () => { img.style.opacity = '1'; });
    }
  });
})();
