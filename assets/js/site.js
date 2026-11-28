// Alto Golfo — interacciones ligeras (sin dependencias)
(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Menú móvil
  var nav = document.querySelector('.nav');
  var toggle = document.querySelector('.nav-toggle');
  if (nav && toggle) {
    toggle.addEventListener('click', function () {
      var abierto = nav.classList.toggle('abierto');
      toggle.setAttribute('aria-expanded', abierto ? 'true' : 'false');
    });
    nav.querySelectorAll('.nav-links a').forEach(function (a) {
      a.addEventListener('click', function () {
        nav.classList.remove('abierto');
        toggle.setAttribute('aria-expanded', 'false');
      });
    });
  }

  // Video del hero: primero se ve la foto; el video se carga cuando la página terminó
  var hero = document.querySelector('.hero');
  var video = hero && hero.querySelector('video[data-src]');
  var pausa = hero && hero.querySelector('.hero-pausa');
  var conn = navigator.connection || {};
  if (video && !reduce && !conn.saveData && window.innerWidth >= 640) {
    window.addEventListener('load', function () {
      setTimeout(function () {
        video.src = video.getAttribute('data-src');
        video.addEventListener('playing', function () {
          video.classList.add('listo');
          if (pausa) pausa.classList.add('visible');
        }, { once: true });
        var p = video.play();
        if (p && p.catch) p.catch(function () {});
      }, 300);
    });
    if (pausa) {
      pausa.addEventListener('click', function () {
        if (video.paused) {
          video.play();
          pausa.setAttribute('aria-label', 'Pausar video de fondo');
          pausa.innerHTML = '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/></svg>';
        } else {
          video.pause();
          pausa.setAttribute('aria-label', 'Reproducir video de fondo');
          pausa.innerHTML = '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 5l12 7-12 7z"/></svg>';
        }
      });
    }
  }

  // Revelado al hacer scroll + animación del mapa al entrar en pantalla
  var objetivos = document.querySelectorAll('.revelar, .mapa');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entradas) {
      entradas.forEach(function (e) {
        if (!e.isIntersecting) return;
        e.target.classList.add(e.target.classList.contains('mapa') ? 'anim' : 'visto');
        io.unobserve(e.target);
      });
    }, { threshold: 0.2 });
    objetivos.forEach(function (el) { io.observe(el); });
  } else {
    objetivos.forEach(function (el) { el.classList.add('visto'); });
  }

  // Flechas del carril de productos
  document.querySelectorAll('[data-rail]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var rail = document.getElementById(btn.getAttribute('data-rail'));
      if (!rail) return;
      var dir = btn.getAttribute('data-dir') === 'prev' ? -1 : 1;
      rail.scrollBy({ left: dir * 360, behavior: reduce ? 'auto' : 'smooth' });
    });
  });

  // Video de YouTube: solo se carga al hacer clic
  document.querySelectorAll('.yt[data-id]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var f = document.createElement('iframe');
      f.src = 'https://www.youtube-nocookie.com/embed/' + btn.getAttribute('data-id') + '?autoplay=1&rel=0';
      f.title = btn.getAttribute('data-title') || 'Video';
      f.allow = 'autoplay; encrypted-media; picture-in-picture';
      f.allowFullscreen = true;
      btn.replaceWith(f);
    });
  });
})();
