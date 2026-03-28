/* JobPortal – main.js */
document.addEventListener('DOMContentLoaded', function () {

  // ── Auto-dismiss alerts ──────────────────────────────────
  document.querySelectorAll('.alert[data-auto-dismiss]').forEach(function (el) {
    setTimeout(function () {
      el.style.transition = 'opacity .4s';
      el.style.opacity = '0';
      setTimeout(function () { el.remove(); }, 400);
    }, 4000);
  });

  // ── Activate current nav link ────────────────────────────
  const path = window.location.pathname;
  document.querySelectorAll('.nav-link').forEach(function (link) {
    if (link.getAttribute('href') === path) link.classList.add('active');
  });

  // ── Sidebar active link ──────────────────────────────────
  document.querySelectorAll('.sidebar-nav a').forEach(function (link) {
    if (link.getAttribute('href') === path) link.classList.add('active');
  });

  // ── Save-job AJAX toggle ─────────────────────────────────
  document.querySelectorAll('.btn-save-job').forEach(function (btn) {
    btn.addEventListener('click', function (e) {
      e.preventDefault();
      const url = btn.dataset.url;
      const icon = btn.querySelector('i');
      fetch(url, {
        method: 'POST',
        headers: { 'X-CSRFToken': getCookie('csrftoken'), 'X-Requested-With': 'XMLHttpRequest' }
      }).then(function (r) { return r.json(); }).then(function (data) {
        if (data.saved) {
          icon.classList.replace('far', 'fas');
          btn.classList.add('btn-warning');
          btn.classList.remove('btn-outline-secondary');
        } else {
          icon.classList.replace('fas', 'far');
          btn.classList.remove('btn-warning');
          btn.classList.add('btn-outline-secondary');
        }
      }).catch(function () {});
    });
  });

  // ── Character counter for textareas ─────────────────────
  document.querySelectorAll('textarea[maxlength]').forEach(function (ta) {
    const max = parseInt(ta.getAttribute('maxlength'));
    const counter = document.createElement('small');
    counter.className = 'form-text text-end d-block';
    counter.textContent = '0 / ' + max;
    ta.parentNode.appendChild(counter);
    ta.addEventListener('input', function () {
      counter.textContent = ta.value.length + ' / ' + max;
    });
  });

  // ── Slug auto-generate ───────────────────────────────────
  const titleInput = document.getElementById('id_title');
  const slugInput  = document.getElementById('id_slug');
  if (titleInput && slugInput && slugInput.value === '') {
    titleInput.addEventListener('input', function () {
      slugInput.value = titleInput.value
        .toLowerCase().trim()
        .replace(/[^\w\s-]/g, '')
        .replace(/[\s_-]+/g, '-')
        .replace(/^-+|-+$/g, '');
    });
  }

  // ── Profile picture preview ──────────────────────────────
  const picInput = document.getElementById('id_profile_picture');
  if (picInput) {
    picInput.addEventListener('change', function () {
      const file = this.files[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = function (e) {
        const preview = document.getElementById('profile-pic-preview');
        if (preview) preview.src = e.target.result;
      };
      reader.readAsDataURL(file);
    });
  }

  // ── Tooltip init ─────────────────────────────────────────
  if (typeof bootstrap !== 'undefined') {
    document.querySelectorAll('[data-bs-toggle="tooltip"]').forEach(function (el) {
      new bootstrap.Tooltip(el);
    });
  }

  // ── Smooth scroll for anchor links ──────────────────────
  document.querySelectorAll('a[href^="#"]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      const target = document.querySelector(this.getAttribute('href'));
      if (target) {
        e.preventDefault();
        target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    });
  });
});

function getCookie(name) {
  let cookieValue = null;
  if (document.cookie && document.cookie !== '') {
    document.cookie.split(';').forEach(function (cookie) {
      const c = cookie.trim();
      if (c.startsWith(name + '=')) cookieValue = decodeURIComponent(c.substring(name.length + 1));
    });
  }
  return cookieValue;
}
