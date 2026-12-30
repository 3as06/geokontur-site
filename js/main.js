/* ГЕОКОНТУР — интерактив сайта */
(function () {
  document.documentElement.classList.remove('no-js');

  // Тень у шапки при прокрутке
  var header = document.querySelector('.header');
  function onScroll() { if (header) header.classList.toggle('is-scrolled', window.scrollY > 8); }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Мобильное меню
  var burger = document.querySelector('.burger');
  var nav = document.querySelector('.nav');
  if (burger && nav) {
    burger.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      burger.setAttribute('aria-expanded', open);
      burger.setAttribute('aria-label', open ? 'Закрыть меню' : 'Открыть меню');
      document.body.style.overflow = open ? 'hidden' : '';
    });
    nav.addEventListener('click', function (e) {
      if (e.target.closest('a')) {
        nav.classList.remove('is-open');
        burger.setAttribute('aria-expanded', 'false');
        document.body.style.overflow = '';
      }
    });
  }

  // Выпадающее меню «Услуги» (клик — для мобильных и клавиатуры)
  document.querySelectorAll('.nav__item--drop > .nav__link').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var item = btn.parentElement;
      var open = item.classList.toggle('is-open');
      btn.setAttribute('aria-expanded', open);
    });
  });
  document.addEventListener('click', function (e) {
    document.querySelectorAll('.nav__item--drop.is-open').forEach(function (item) {
      if (!item.contains(e.target) && window.innerWidth > 1024) {
        item.classList.remove('is-open');
        item.querySelector('.nav__link').setAttribute('aria-expanded', 'false');
      }
    });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') {
      document.querySelectorAll('.nav__item--drop.is-open').forEach(function (item) { item.classList.remove('is-open'); });
    }
  });

  // Подсветка активного раздела в якорном меню
  var anchorLinks = document.querySelectorAll('.anchor-nav a, .price-side a');
  if (anchorLinks.length && 'IntersectionObserver' in window) {
    var map = {};
    anchorLinks.forEach(function (a) {
      var id = a.getAttribute('href').slice(1);
      (map[id] = map[id] || []).push(a);
    });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          anchorLinks.forEach(function (a) { a.classList.remove('is-active'); });
          (map[en.target.id] || []).forEach(function (a) { a.classList.add('is-active'); });
        }
      });
    }, { rootMargin: '-40% 0px -55% 0px' });
    Object.keys(map).forEach(function (id) { var el = document.getElementById(id); if (el) io.observe(el); });
  }

  // Плавное появление блоков
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var reveals = document.querySelectorAll('.reveal');
  if (!reduce && 'IntersectionObserver' in window) {
    var ro = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('is-in'); ro.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    reveals.forEach(function (el) { ro.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add('is-in'); });
  }

  // Запуск один раз, когда блок появился на экране
  function onceVisible(el, margin, fn) {
    if (!('IntersectionObserver' in window)) { fn(); return; }
    var o = new IntersectionObserver(function (en) {
      if (en.some(function (e) { return e.isIntersecting; })) { o.disconnect(); fn(); }
    }, { rootMargin: margin });
    o.observe(el);
  }

  // Пять направлений: волна 1 → 5. На сенсорных экранах, где нет наведения, клинья остаются.
  document.querySelectorAll('[data-five]').forEach(function (five) {
    var items = five.querySelectorAll('.five__item');
    var touch = window.matchMedia('(hover: none)').matches;
    if (reduce) { if (touch) items.forEach(function (el) { el.classList.add('is-lit'); }); return; }
    onceVisible(five, '0px 0px -20% 0px', function () {
      items.forEach(function (el, i) {
        setTimeout(function () { el.classList.add('is-lit'); }, 200 + i * 220);
        if (!touch) setTimeout(function () { el.classList.remove('is-lit'); }, 900 + i * 220);
      });
    });
  });

  // Карта присутствия: заливка от Москвы, подсказки, выделение округа
  document.querySelectorAll('[data-geo]').forEach(function (map) {
    var regs = map.querySelectorAll('.geo__r');
    var tip = map.querySelector('.geo__tip');
    var chips = map.parentElement.querySelectorAll('.geo__chip');
    var pinned = null;
    if (reduce) map.classList.add('is-in', 'is-done');
    else onceVisible(map, '0px 0px -30% 0px', function () {
      map.classList.add('is-in');
      setTimeout(function () { map.classList.add('is-done'); }, 2600);
    });

    function focus(fo) {
      map.classList.toggle('has-focus', !!fo);
      regs.forEach(function (r) { r.classList.toggle('is-focus', r.dataset.fo === fo && r.classList.contains('is-on')); });
    }
    chips.forEach(function (c) {
      c.setAttribute('aria-pressed', 'false');
      c.addEventListener('mouseenter', function () { focus(c.dataset.fo); });
      c.addEventListener('mouseleave', function () { focus(pinned); });
      c.addEventListener('click', function () {
        pinned = pinned === c.dataset.fo ? null : c.dataset.fo;
        chips.forEach(function (x) { x.setAttribute('aria-pressed', x.dataset.fo === pinned); });
        focus(pinned);
      });
    });

    function show(e) {
      var r = e.target.closest('.geo__r');
      if (!r) { tip.hidden = true; return; }
      tip.textContent = r.dataset.name;
      var s = document.createElement('small');
      s.textContent = r.classList.contains('is-on') ? 'Работаем в регионе' : 'Выезд по согласованию';
      tip.appendChild(s);
      tip.hidden = false;
      var b = map.getBoundingClientRect();
      var x = Math.min(Math.max(e.clientX - b.left + 14, 0), b.width - tip.offsetWidth);
      var y = e.clientY - b.top - tip.offsetHeight - 12;
      tip.style.transform = 'translate(' + x + 'px,' + y + 'px)';
    }
    map.addEventListener('pointermove', show);
    map.addEventListener('click', show);
    map.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse') tip.hidden = true; });
  });

  // Маска телефона
  document.querySelectorAll('input[type="tel"]').forEach(function (input) {
    input.addEventListener('input', function () {
      var d = input.value.replace(/\D/g, '');
      if (d.startsWith('8')) d = '7' + d.slice(1);
      if (!d.startsWith('7')) d = '7' + d;
      d = d.slice(0, 11);
      var r = '+7';
      if (d.length > 1) r += ' (' + d.slice(1, 4);
      if (d.length >= 4) r += ') ' + d.slice(4, 7);
      if (d.length >= 7) r += '-' + d.slice(7, 9);
      if (d.length >= 9) r += '-' + d.slice(9, 11);
      input.value = r;
    });
  });

  // Формы заявки.
  // ВАЖНО: сейчас форма только показывает сообщение «Заявка отправлена».
  // Чтобы заявки приходили на почту / в Telegram, подключите обработчик
  // (например, PHP-скрипт на хостинге, Formspree, или бота) — место отмечено ниже.
  document.querySelectorAll('form[data-lead]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var ok = true;
      form.querySelectorAll('[required]').forEach(function (f) {
        var field = f.closest('.field');
        var bad = f.type === 'checkbox' ? !f.checked : (f.type === 'tel' ? f.value.replace(/\D/g, '').length < 11 : !f.value.trim());
        if (field) field.classList.toggle('has-error', bad);
        if (bad && ok) { f.focus(); ok = false; }
        if (bad && f.type === 'checkbox') ok = false;
      });
      if (!ok) return;
      // >>> Здесь отправка данных: fetch('/send.php', { method: 'POST', body: new FormData(form) })
      form.closest('.form').classList.add('is-sent');
    });
  });

  // Год в подвале
  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
