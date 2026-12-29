# -*- coding: utf-8 -*-
import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

P = {  # пути иконок (стиль Lucide, stroke)
 'phone': '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
 'mail': '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
 'pin': '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
 'clock': '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 'arrow': '<path d="M5 12h14M13 5l7 7-7 7"/>',
 'down': '<path d="m6 9 6 6 6-6"/>',
 'check': '<path d="M20 6 9 17l-5-5"/>',
 'check-circle': '<circle cx="12" cy="12" r="10"/><path d="m8 12 3 3 5-6"/>',
 'shield': '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
 'award': '<circle cx="12" cy="8" r="6"/><path d="M15.5 13 17 22l-5-3-5 3 1.5-9"/>',
 'file': '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M16 13H8M16 17H8M10 9H8"/>',
 'home': '<path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/>',
 'building': '<rect x="4" y="2" width="16" height="20" rx="1"/><path d="M9 22v-4h6v4M8 6h.01M16 6h.01M12 6h.01M12 10h.01M12 14h.01M16 10h.01M16 14h.01M8 10h.01M8 14h.01"/>',
 'ruler': '<path d="M21.3 15.3 8.7 2.7a1 1 0 0 0-1.4 0L2.7 7.3a1 1 0 0 0 0 1.4l12.6 12.6a1 1 0 0 0 1.4 0l4.6-4.6a1 1 0 0 0 0-1.4z"/><path d="m7.5 10.5 2-2M10.5 13.5l2-2M13.5 16.5l2-2"/>',
 'target': '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="5"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4"/>',
 'layers': '<path d="m12 2 10 5-10 5L2 7z"/><path d="m2 17 10 5 10-5M2 12l10 5 10-5"/>',
 'satellite': '<path d="M13 7 9 3 5 7l4 4M17 11l4 4-4 4-4-4M8 12l4 4 6-6-4-4z"/><path d="m16 8 3-3M9 21a6 6 0 0 0-6-6"/>',
 'compass': '<circle cx="12" cy="12" r="10"/><path d="m16.2 7.8-2.1 6.3-6.3 2.1 2.1-6.3z"/>',
 'mountain': '<path d="m8 3 4 8 5-5 5 15H2z"/>',
 'route': '<circle cx="6" cy="19" r="3"/><circle cx="18" cy="5" r="3"/><path d="M9 19h8.5a3.5 3.5 0 0 0 0-7h-11a3.5 3.5 0 0 1 0-7H15"/>',
 'scan': '<path d="M3 7V5a2 2 0 0 1 2-2h2M17 3h2a2 2 0 0 1 2 2v2M21 17v2a2 2 0 0 1-2 2h-2M7 21H5a2 2 0 0 1-2-2v-2M7 12h10"/>',
 'image': '<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-5-5L5 21"/>',
 'user': '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
 'users': '<circle cx="9" cy="8" r="4"/><path d="M2 21a7 7 0 0 1 14 0M16 3.1a4 4 0 0 1 0 7.8M22 21a7 7 0 0 0-5-6.7"/>',
 'star': '<path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>',
 'plus': '<path d="M12 5v14M5 12h14"/>',
 'send': '<path d="m22 2-7 20-4-9-9-4z"/><path d="M22 2 11 13"/>',
 'menu': '<path d="M4 6h16M4 12h16M4 18h16"/>',
 'info': '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4M12 8h.01"/>',
 'chat': '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
 'tool': '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9z"/>',
 'grid': '<rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/>',
 'activity': '<path d="M22 12h-4l-3 9L9 3l-3 9H2"/>',
 'drill': '<path d="M12 2v6M9 8h6l-1 5h-4zM12 13v9M8 22h8"/>',
 'fence': '<path d="M4 3 2 5v15h4V5zM12 3l-2 2v15h4V5zM20 3l-2 2v15h4V5zM6 8h4M6 15h4M14 8h4M14 15h4"/>',
 'zap': '<path d="M13 2 3 14h9l-1 8 10-12h-9z"/>',
 'download': '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4M7 10l5 5 5-5M12 15V3"/>',
 'map': '<path d="m1 6 7-4 8 4 7-4v16l-7 4-8-4-7 4z"/><path d="M8 2v16M16 6v16"/>',
 'briefcase': '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
 'calc': '<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M8 6h8M8 14h.01M12 14h.01M16 14h.01M8 18h.01M12 18h.01M16 18h.01M8 10h.01M12 10h.01M16 10h.01"/>',
}
def i(name, cls='ico'):
    return '<svg class="%s" viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % (cls, P[name])

def ph(label, hint='Место для фото', cls='', icon='image'):
    return '<div class="ph %s" role="img" aria-label="Место для фотографии: %s">%s<span class="ph__label">%s</span><span class="ph__hint">%s</span></div>' % (cls, label, i(icon), label, hint)

def T(s):  # плейсхолдер текста для замены
    return '<span class="placeholder-text">%s</span>' % s

PHONE = '+7 (000) 000-00-00'
PHONE_HREF = 'tel:+70000000000'
EMAIL = 'info@ваш-домен.ru'
ADDRESS = 'г. Москва, ул. ________, д. __, офис __'
HOURS = 'Пн–Пт 9:00–18:00'
NAME = 'ГЕОКОНТУР'

LOGO = '''<a class="logo" href="index.html" aria-label="%s — на главную">
  <svg class="logo__mark" viewBox="0 0 40 40" aria-hidden="true">
    <rect width="40" height="40" rx="4" fill="#0B1A2B"/>
    <path d="M8 30 20 9l12 21z" fill="none" stroke="#F2802A" stroke-width="2.4" stroke-linejoin="round"/>
    <circle cx="20" cy="23" r="3.2" fill="#fff"/>
    <path d="M20 14v18M11 23h18" stroke="#fff" stroke-width="1.2" opacity=".55"/>
  </svg>
  <span class="logo__text"><span class="logo__name">%s</span><span class="logo__sub">Инженерная геодезия</span></span>
</a>''' % (NAME, NAME)

MEGA = '''
<div class="mega" role="region" aria-label="Каталог услуг">
  <div><div class="mega__title">Частным клиентам</div><ul>
    <li><a href="services.html#private">Топосъёмка участка</a></li>
    <li><a href="services.html#private">Вынос границ участка</a></li>
    <li><a href="services.html#private">Геология участка</a></li>
    <li><a href="services.html#private">Технический план дома</a></li>
    <li><a href="services.html#private">Ситуационный план</a></li></ul></div>
  <div><div class="mega__title">Съёмки и координаты</div><ul>
    <li><a href="services.html#survey">Топоплан для проекта</a></li>
    <li><a href="services.html#survey">Съёмка коммуникаций</a></li>
    <li><a href="services.html#survey">Лазерное сканирование</a></li>
    <li><a href="services.html#survey">Фасадная съёмка</a></li>
    <li><a href="services.html#survey">Пересчёт координат</a></li></ul></div>
  <div><div class="mega__title">Геодезия для стройки</div><ul>
    <li><a href="services.html#construction">Создание ГРО</a></li>
    <li><a href="services.html#construction">Разбивочные работы</a></li>
    <li><a href="services.html#construction">Вынос осей</a></li>
    <li><a href="services.html#construction">Исполнительная съёмка</a></li>
    <li><a href="services.html#construction">Сопровождение строительства</a></li></ul></div>
  <div><div class="mega__title">Инженерные изыскания</div><ul>
    <li><a href="services.html#research">Геодезические изыскания</a></li>
    <li><a href="services.html#research">Геоподоснова</a></li>
    <li><a href="services.html#research">Геологические изыскания</a></li>
    <li><a href="services.html#research">Геотехнические изыскания</a></li>
    <li><a href="services.html#research">Гидрогеология</a></li></ul></div>
  <div class="mega__foot">
    <a class="link-arrow" href="services.html">Все услуги %s</a>
    <a class="link-arrow" href="prices.html">Цены на работы %s</a>
  </div>
</div>''' % (i('arrow', ''), i('arrow', ''))

def header(active):
    def cur(p): return ' aria-current="page"' if p == active else ''
    return '''<a class="skip-link" href="#main">Перейти к содержимому</a>
<div class="topbar"><div class="container">
  <div class="topbar__group">
    <span class="topbar__item">%s Москва и Московская область</span>
    <span class="topbar__item topbar__group--hide">%s %s</span>
  </div>
  <div class="topbar__group">
    <a class="topbar__item" href="mailto:%s">%s %s</a>
    <span class="topbar__item topbar__group--hide">%s Лицензия и допуск СРО</span>
  </div>
</div></div>
<header class="header"><div class="container">
  %s
  <nav class="nav" aria-label="Основное меню">
    <ul class="nav__list">
      <li class="nav__item"><a class="nav__link" href="index.html"%s>Главная</a></li>
      <li class="nav__item nav__item--drop">
        <button class="nav__link" type="button" aria-expanded="false"%s>Услуги %s</button>
        %s
      </li>
      <li class="nav__item"><a class="nav__link" href="prices.html"%s>Цены</a></li>
      <li class="nav__item"><a class="nav__link" href="about.html"%s>О компании</a></li>
      <li class="nav__item"><a class="nav__link" href="contacts.html"%s>Контакты</a></li>
    </ul>
    <div class="nav__mobile-cta">
      <a class="btn btn--outline" href="%s">%s %s</a>
      <a class="btn btn--primary" href="contacts.html#form">Оставить заявку</a>
    </div>
  </nav>
  <div class="header__actions">
    <div class="header__phone"><a href="%s">%s</a><span>%s</span></div>
    <a class="btn btn--primary btn--sm" href="contacts.html#form">Оставить заявку</a>
    <button class="burger" type="button" aria-label="Открыть меню" aria-expanded="false">%s</button>
  </div>
</div></header>
''' % (i('pin'), i('clock'), HOURS, EMAIL, i('mail'), EMAIL, i('shield'), LOGO,
       cur('index'), (' style="color:var(--accent)"' if active == 'services' else ''), i('down'), MEGA,
       cur('prices'), cur('about'), cur('contacts'),
       PHONE_HREF, i('phone'), PHONE, PHONE_HREF, PHONE, HOURS, i('menu'))

FOOTER = '''
<footer class="footer"><div class="container">
  <div class="footer__top">
    <div>
      %s
      <p class="footer__about">Инженерно-геодезическая компания. Геодезия, топосъёмка и инженерные изыскания для частных клиентов, проектировщиков и застройщиков в Москве и Московской области.</p>
      <div class="socials">
        <a href="#" aria-label="ВКонтакте">VK</a>
        <a href="#" aria-label="Telegram">TG</a>
        <a href="#" aria-label="MAX">MX</a>
      </div>
    </div>
    <div>
      <h4>Услуги</h4>
      <ul>
        <li><a href="services.html#private">Частным клиентам</a></li>
        <li><a href="services.html#survey">Съёмки и координаты</a></li>
        <li><a href="services.html#construction">Геодезия для стройки</a></li>
        <li><a href="services.html#research">Инженерные изыскания</a></li>
        <li><a href="services.html#more">Другие работы</a></li>
      </ul>
    </div>
    <div>
      <h4>Компания</h4>
      <ul>
        <li><a href="about.html">О компании</a></li>
        <li><a href="about.html#licenses">Лицензии и СРО</a></li>
        <li><a href="about.html#team">Команда</a></li>
        <li><a href="prices.html">Цены</a></li>
        <li><a href="contacts.html">Контакты и реквизиты</a></li>
      </ul>
    </div>
    <div>
      <h4>Контакты</h4>
      <ul>
        <li><a class="footer__phone" href="%s">%s</a></li>
        <li>%s</li>
        <li><a href="mailto:%s">%s</a></li>
        <li>%s</li>
      </ul>
    </div>
  </div>
  <div class="footer__bottom">
    <span>© <span data-year>2026</span> ООО «%s». Все права защищены. Цены на сайте не являются публичной офертой.</span>
    <a href="privacy.html">Политика конфиденциальности</a>
  </div>
</div></footer>
<script src="js/main.js"></script>
</body>
</html>
''' % (LOGO, PHONE_HREF, PHONE, HOURS, EMAIL, EMAIL, ADDRESS, NAME)

def head(title, desc):
    return '''<!DOCTYPE html>
<html lang="ru" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<meta name="theme-color" content="#0B1A2B">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&family=Source+Sans+3:wght@400;500;600&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
<link rel="icon" href="data:image/svg+xml,%%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 40'%%3E%%3Crect width='40' height='40' rx='4' fill='%%230B1A2B'/%%3E%%3Cpath d='M8 30 20 9l12 21z' fill='none' stroke='%%23F2802A' stroke-width='3'/%%3E%%3C/svg%%3E">
</head>
<body>
''' % (title, desc)

CONTOURS = '''<svg class="hero__contours" viewBox="0 0 1440 720" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <g fill="none" stroke="#3D6A96" stroke-width="1">
    <path d="M1060 120c120-40 260 10 300 110s-30 220-150 250-260-20-300-120 30-200 150-240z"/>
    <path d="M1040 80c150-60 330 0 380 130s-40 280-190 320-330-30-380-160 40-230 190-290z" opacity=".8"/>
    <path d="M1020 40c180-80 400-10 460 150s-50 340-230 390-400-40-460-200 50-260 230-340z" opacity=".6"/>
    <path d="M990 0c210-100 470-20 540 170s-60 400-270 460-470-50-540-240 60-290 270-390z" opacity=".45"/>
    <path d="M1100 170c80-25 170 10 195 75s-20 140-100 160-170-15-195-80 20-130 100-155z"/>
    <path d="M1140 215c40-12 85 5 97 38s-10 70-50 80-85-8-97-40 10-65 50-78z" stroke="#F2802A" opacity=".7"/>
    <path d="M-60 620c160-90 360-70 480 10s180 120 320 90" opacity=".5"/>
    <path d="M-60 670c170-100 390-80 520 10s200 130 350 100" opacity=".35"/>
    <path d="M-60 570c150-80 330-60 440 10s160 110 290 80" opacity=".6"/>
  </g>
</svg><div class="hero__grid" aria-hidden="true"></div>'''

def page_hero(crumb, eyebrow, h1, lead, extra=''):
    return '''<section class="page-hero">%s<div class="container">
  <ol class="crumbs" aria-label="Навигация"><li><a href="index.html">Главная</a></li><li aria-current="page">%s</li></ol>
  <div class="eyebrow">%s</div>
  <h1>%s</h1>
  <p>%s</p>%s
</div></section>''' % (CONTOURS, crumb, eyebrow, h1, lead, extra)

def lead_form(title='Рассчитаем стоимость', sub='Опишите задачу или пришлите ТЗ, кадастровый номер — инженер перезвонит в течение рабочего дня.', fid='f1'):
    return '''<div class="form" id="form">
  <div class="form__body">
    <h3>%s</h3>
    <p class="form__sub">%s</p>
    <form data-lead novalidate>
      <div class="form__row">
        <div class="field"><label for="%s-name">Ваше имя</label><input id="%s-name" name="name" autocomplete="name" required><span class="field__error">Укажите имя</span></div>
        <div class="field"><label for="%s-tel">Телефон</label><input id="%s-tel" name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="+7 (___) ___-__-__" required><span class="field__error">Введите номер полностью</span></div>
      </div>
      <div class="field"><label for="%s-svc">Что нужно сделать</label>
        <select id="%s-svc" name="service">
          <option>Пока не знаю — нужна консультация</option>
          <option>Топосъёмка участка</option>
          <option>Вынос границ участка</option>
          <option>Вынос осей / разбивочные работы</option>
          <option>Исполнительная съёмка</option>
          <option>Сопровождение строительства</option>
          <option>Создание ГРО</option>
          <option>Инженерные изыскания</option>
          <option>Геология участка</option>
          <option>Другое</option>
        </select></div>
      <div class="field"><label for="%s-msg">Комментарий <span style="color:var(--muted);font-weight:400">— необязательно</span></label><textarea id="%s-msg" name="message" placeholder="Адрес объекта, площадь, сроки, кадастровый номер"></textarea></div>
      <label class="check field"><input type="checkbox" name="agree" required checked> <span>Согласен на обработку персональных данных в соответствии с <a href="privacy.html">политикой конфиденциальности</a></span></label>
      <button class="btn btn--primary btn--block" type="submit">Отправить заявку %s</button>
    </form>
  </div>
  <div class="form__ok" role="status">%s<h3>Заявка отправлена</h3><p class="form__sub">Спасибо! Инженер свяжется с вами в рабочее время.</p></div>
</div>''' % (title, sub, fid, fid, fid, fid, fid, fid, fid, fid, i('send', 'ico'), i('check-circle'))

def cta_section(title='Не уверены, какие работы нужны?', text='Опишите задачу — практикующий инженер подскажет решение, состав работ и ориентировочную стоимость. Бесплатно и без лишних услуг.', fid='f1'):
    return '''<section class="section section--dark" id="request">%s<div class="container"><div class="cta">
  <div class="reveal">
    <div class="eyebrow">Заявка</div>
    <h2>%s</h2>
    <p class="lead" style="color:var(--on-dark-muted)">%s</p>
    <ul class="cta__contacts">
      <li><span class="ico-box">%s</span><div><small>Телефон</small><a href="%s">%s</a></div></li>
      <li><span class="ico-box">%s</span><div><small>Почта</small><a href="mailto:%s">%s</a></div></li>
      <li><span class="ico-box">%s</span><div><small>Мессенджеры</small><a href="#">Telegram</a> · <a href="#">MAX</a> · <a href="#">WhatsApp</a></div></li>
      <li><span class="ico-box">%s</span><div><small>Режим работы</small><b>%s</b></div></li>
    </ul>
  </div>
  <div class="reveal">%s</div>
</div></div></section>''' % (CONTOURS, title, text, i('phone'), PHONE_HREF, PHONE, i('mail'), EMAIL, EMAIL, i('chat'), i('clock'), HOURS, lead_form(fid=fid))

def write(name, title, desc, active, body):
    with open(os.path.join(OUT, name), 'w', encoding='utf-8', newline='\n') as f:
        f.write(head(title, desc) + header(active) + '<main id="main">\n' + body + '\n</main>' + FOOTER)

ARROW = i('arrow', '')

# ====================== ГЛАВНАЯ ======================
def task(q, a, href, n):
    return '<a class="task" href="%s"><span class="task__num">%02d</span><span class="task__q">%s</span><span class="task__a">%s</span><span class="task__more">Подробнее %s</span></a>' % (href, n, q, a, ARROW)

tasks_home = [
 ('Ставите забор или спорите о границе с соседом', 'Вынесем границы участка на местность по сведениям ЕГРН, закрепим точки межевыми знаками.', 'services.html#private'),
 ('Подводите газ, воду или электричество', 'Подготовим ситуационный план и топосъёмку для заявки в сетевую организацию.', 'services.html#private'),
 ('Проектируете дом', 'Выполним топографическую съёмку участка М 1:500 — основу для архитектора.', 'services.html#private'),
 ('Выбираете фундамент', 'Пробурим скважины, исследуем грунт в лаборатории, дадим отчёт с рекомендациями.', 'services.html#private'),
 ('Начинаете строить дом', 'Вынесем оси дома на участок по проекту, оформим акт разбивки.', 'services.html#construction'),
 ('Построили дом, баню или гараж', 'Подготовим технический план для постановки объекта на кадастровый учёт.', 'services.html#private'),
 ('В выписке ЕГРН координаты, а навигатор их не понимает', 'Переведём координаты МСК-50 в GPS (WGS-84) и обратно.', 'services.html#survey'),
]
tasks_build = [
 ('На площадке нет опорных точек', 'Создадим геодезическую разбивочную основу (ГРО): заложим пункты по нормативам.', 'services.html#construction'),
 ('Получили ГРО от заказчика', 'Проверим пункты разбивочной основы до начала работ и оформим акт.', 'services.html#construction'),
 ('Нужно перенести проект на площадку', 'Вынесем оси и точки: сваи, колонны, анкерные болты, конструктивы.', 'services.html#construction'),
 ('На стройке нет своего геодезиста', 'Возьмём геодезию на себя на весь срок строительства — с фиксированной ставкой.', 'services.html#construction'),
 ('Сдаёте выполненные работы', 'Сделаем исполнительную съёмку и подготовим исполнительные схемы.', 'services.html#construction'),
 ('Начинаете проектировать', 'Выполним инженерно-геодезические и геологические изыскания для проекта и экспертизы.', 'services.html#research'),
 ('Согласуете объект у аэродрома', 'Пересчитаем координаты в ПЗ-90.11 / ПЗ-90.02 для Росавиации.', 'services.html#survey'),
]
def task_grid(lst):
    s = ''.join(task(q, a, h, n + 1) for n, (q, a, h) in enumerate(lst))
    s += '<a class="task task--cta" href="contacts.html#form"><span class="task__num">—</span><span class="task__q">Не нашли свою задачу?</span><span class="task__a">Опишите её — подскажем, что нужно, и лишнего не предложим.</span><span class="task__more">Задать вопрос %s</span></a>' % ARROW
    return '<div class="task-grid">%s</div>' % s

def dir_card(n, title, items, href, photo):
    lis = ''.join('<li>%s</li>' % x for x in items)
    return '<a class="dir reveal" href="%s">%s<div class="dir__body"><div class="dir__num">%s</div><h3>%s</h3><ul>%s</ul><span class="link-arrow">Подробнее %s</span></div></a>' % (href, ph(photo), n, title, lis, ARROW)

steps_data = [
 ('Заявка', 'Описываете задачу или присылаете ТЗ, проект, кадастровый номер.'),
 ('Состав и цена', 'Подбираем работы под задачу и называем точную стоимость и сроки.'),
 ('Выезд на объект', 'Геодезист с поверенным оборудованием выполняет измерения.'),
 ('Обработка', 'Камеральная обработка, контроль точности, подготовка чертежей.'),
 ('Документы', 'Передаём акт, схему, план или технический отчёт.'),
]
def steps(light=False):
    s = ''.join('<div class="step reveal"><div class="step__head"><span class="step__num">%02d</span><span class="step__line"></span></div><div><h3>%s</h3><p>%s</p></div></div>' % (n + 1, t, d) for n, (t, d) in enumerate(steps_data))
    return '<div class="steps%s">%s</div>' % (' steps--light' if light else '', s)

deliver_data = [
 ('Топографическая съёмка', 'Топографический план М 1:500 в DWG и PDF'),
 ('Вынос осей, разбивочные работы', 'Акт разбивки и исполнительная схема'),
 ('Вынос границ участка', 'Акт выноса границ со схемой привязок'),
 ('Создание ГРО', 'Технический отчёт, каталог координат и высот, схема ГРО, акты'),
 ('Исполнительная съёмка', 'Исполнительные схемы для сдачи этапов'),
 ('Инженерные изыскания', 'Технический отчёт для проекта и экспертизы'),
 ('Мониторинг деформаций', 'Ведомость перемещений после каждого цикла, итоговый отчёт'),
 ('Геология участка', 'Отчёт с разрезами скважин и свойствами грунтов'),
]
def deliver():
    rows = ''.join('<div class="deliver__row"><span class="deliver__work">%s</span><span class="deliver__doc">%s%s</span></div>' % (w, i('file'), d) for w, d in deliver_data)
    return '<div class="deliver">%s</div>' % rows

def stars():
    return '<div class="review__stars" aria-label="Оценка 5 из 5">' + ''.join('<svg viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % P['star'] for _ in range(5)) + '</div>'

def review(text, who, what):
    return '<article class="review reveal">%s<p class="review__text">%s</p><div class="review__author"><span class="review__avatar">%s</span><div><strong>%s</strong><span>%s</span></div></div></article>' % (stars(), text, i('user'), who, what)

reviews_html = '<div class="reviews">' + \
  review('«Обратились за выносом осей под фундамент дома. Геодезист приехал на следующий день, всё выставил и подробно объяснил строителям. Документы получили сразу.»', 'Имя Фамилия', 'Частный дом, Московская обл.') + \
  review('«Заказывали топосъёмку участка для проекта и подключения газа. Сделали быстро, план приняли без замечаний. Отдельно спасибо за консультацию по документам.»', 'Имя Фамилия', 'Топосъёмка участка') + \
  review('«Компания ведёт геодезическое сопровождение на нашем объекте. Работают чётко, исполнительная документация всегда в срок, замечаний от технадзора нет.»', 'Имя Фамилия', 'Генподрядчик, жилой комплекс') + '</div>'

home = '''
<section class="hero">%s<div class="container">
  <div>
    <div class="eyebrow">Геодезическая компания · Москва и область</div>
    <h1>Точная геодезия для&nbsp;стройки, проекта и&nbsp;<em>вашего участка</em></h1>
    <p class="hero__lead">Инженерно-геодезическая организация с лицензией и допуском СРО. Работаем с частными владельцами, проектировщиками и застройщиками — от участка под дом до мостов и автодорог.</p>
    <div class="btn-row">
      <a class="btn btn--primary" href="#help">Чем мы можем помочь %s</a>
      <a class="btn btn--ghost-light" href="contacts.html#form">Рассчитать стоимость</a>
    </div>
    <div class="hero__badges">
      <span class="badge">%s Лицензия на геодезические работы</span>
      <span class="badge">%s Допуск СРО</span>
      <span class="badge">%s Поверенное оборудование</span>
    </div>
  </div>
  <div class="hero__media">
    <span class="hero__coords hero__coords--tl">N 55°45′21″ · E 37°37′04″</span>
    %s
    <div class="hero__card"><span class="hero__card-ico">%s</span><div><strong>Выезд от 1 дня</strong><span>по Москве и Московской области</span></div></div>
    <span class="hero__coords hero__coords--br">МСК-50 · М 1:500</span>
  </div>
</div></section>

<section class="stats"><div class="container"><div class="stats__grid">
  <div class="stat"><div class="stat__num">12<sup>+</sup></div><div class="stat__label">лет на рынке инженерной геодезии</div></div>
  <div class="stat"><div class="stat__num">1500<sup>+</sup></div><div class="stat__label">выполненных объектов</div></div>
  <div class="stat"><div class="stat__num">1 мм</div><div class="stat__label">точность на ответственных объектах</div></div>
  <div class="stat"><div class="stat__num">4.9<sup>★</sup></div><div class="stat__label">средняя оценка клиентов</div></div>
</div></div></section>

<section class="section" id="help"><div class="container">
  <div class="section-head reveal">
    <div><div class="eyebrow">Чем мы можем помочь</div><h2>Выберите свою ситуацию — мы подскажем решение</h2></div>
    <p>Не нужно разбираться в терминах. Найдите задачу, с которой столкнулись, — и мы скажем, какие работы нужны и сколько они стоят.</p>
  </div>
  <div data-tabs>
    <div class="tabs__list" role="tablist" aria-label="Тип задачи">
      <button class="tabs__btn" role="tab" id="t-home" aria-controls="p-home" aria-selected="true">%s Участок и дом</button>
      <button class="tabs__btn" role="tab" id="t-build" aria-controls="p-build" aria-selected="false" tabindex="-1">%s Стройка и проект</button>
    </div>
    <div class="tabs__panel" role="tabpanel" id="p-home" aria-labelledby="t-home">%s</div>
    <div class="tabs__panel" role="tabpanel" id="p-build" aria-labelledby="t-build" hidden>%s</div>
  </div>
</div></section>

<section class="section section--soft"><div class="container">
  <div class="section-head reveal">
    <div><div class="eyebrow">Направления</div><h2>Полный цикл геодезических работ и изысканий</h2></div>
    <p>Выполняем работы своими силами и своим оборудованием: от одной точки выноса до комплексных изысканий и сопровождения стройки на весь срок.</p>
  </div>
  <div class="dir-grid">%s%s%s%s</div>
  <div class="btn-row" style="margin-top:40px">
    <a class="btn btn--primary" href="services.html">Весь каталог услуг %s</a>
    <a class="btn btn--outline" href="prices.html">Смотреть цены</a>
  </div>
</div></section>

<section class="section section--dark">%s<div class="container" style="position:relative">
  <div class="section-head reveal">
    <div><div class="eyebrow">Как мы работаем</div><h2>Пять шагов от заявки до документов</h2></div>
    <p>Прозрачный порядок работы: вы заранее знаете состав работ, стоимость, сроки и то, какие документы получите на выходе.</p>
  </div>
  %s
</div></section>

<section class="section"><div class="container">
  <div class="split">
    <div class="split__media reveal"><div class="media-stack">%s%s</div></div>
    <div class="reveal">
      <div class="eyebrow">О компании</div>
      <h2>Инженеры, которые сами работали в&nbsp;поле</h2>
      <p class="lead">Руководитель компании — инженер-геодезист с многолетним полевым опытом. Поэтому мы подбираем в команду опытных специалистов, а не вчерашних выпускников.</p>
      <ul class="check-list">
        <li>%s<span><strong>Сложные объекты.</strong> Мосты, автодороги, железные дороги, газопроводы, аэропорты — и обычные участки под дом.</span></li>
        <li>%s<span><strong>Честная цена.</strong> Не скрываем стоимость услуг и не навязываем лишних работ.</span></li>
        <li>%s<span><strong>Документы по нормам.</strong> Лицензия, допуск СРО, система качества ISO 9001.</span></li>
      </ul>
      <div class="btn-row"><a class="btn btn--primary" href="about.html">Подробнее о компании %s</a><a class="btn btn--outline" href="about.html#licenses">Лицензии и СРО</a></div>
    </div>
  </div>
</div></section>

<section class="section section--soft"><div class="container">
  <div class="section-head reveal">
    <div><div class="eyebrow">Результат</div><h2>Что вы получите по итогам работ</h2></div>
    <p>Состав документов по вашей задаче назовём при расчёте стоимости. Всё оформляется по действующим нормативам и принимается проектировщиками, технадзором и экспертизой.</p>
  </div>
  %s
</div></section>

<section class="section section--dark"><div class="container">
  <div class="section-head reveal">
    <div><div class="eyebrow">Объекты</div><h2>Работаем на объектах любой сложности</h2></div>
    <p>Основная специализация — линейные и технически сложные объекты, где важна миллиметровая точность.</p>
  </div>
  <div class="obj-grid">
    <figure class="obj obj--lg reveal" style="margin:0">%s<figcaption class="obj__cap"><strong>Мостовой переход</strong><span>ГРО · разбивка</span></figcaption></figure>
    <figure class="obj obj--lg reveal" style="margin:0">%s<figcaption class="obj__cap"><strong>Реконструкция автодороги</strong><span>изыскания · сопровождение</span></figcaption></figure>
    <figure class="obj reveal" style="margin:0">%s<figcaption class="obj__cap"><strong>Газопровод</strong><span>исполнительная</span></figcaption></figure>
    <figure class="obj reveal" style="margin:0">%s<figcaption class="obj__cap"><strong>Жилой комплекс</strong><span>сопровождение</span></figcaption></figure>
    <figure class="obj reveal" style="margin:0">%s<figcaption class="obj__cap"><strong>Частный дом</strong><span>топосъёмка · оси</span></figcaption></figure>
  </div>
</div></section>

<section class="section"><div class="container">
  <div class="section-head reveal">
    <div><div class="eyebrow">Отзывы</div><h2>Что говорят клиенты</h2></div>
    <p>Работаем на репутацию: большая часть заказов приходит по рекомендациям.</p>
  </div>
  %s
</div></section>

<section class="section section--soft" style="padding-top:0;background:#fff"><div class="container">
  <div class="section-head reveal" style="margin-bottom:28px"><div><div class="eyebrow">Ещё услуги</div><h2 style="font-size:1.6rem">Другие виды работ</h2></div></div>
  <div class="tags reveal">
    <a class="tag" href="services.html#more">Мониторинг деформаций</a><a class="tag" href="services.html#more">Нивелирование</a>
    <a class="tag" href="services.html#more">Статическое зондирование</a><a class="tag" href="services.html#more">Штамповые испытания</a>
    <a class="tag" href="services.html#research">Гидрогеологические изыскания</a><a class="tag" href="services.html#more">ППГР</a>
    <a class="tag" href="services.html#survey">Фасадная съёмка</a><a class="tag" href="services.html#more">Кадастровые работы</a>
    <a class="tag" href="services.html#more">Спутниковые измерения GNSS</a><a class="tag" href="services.html#more">Обмерные работы</a>
    <a class="tag" href="services.html#more">Геодезический контроль от заказчика</a>
  </div>
</div></section>

%s
''' % (CONTOURS, ARROW, i('award'), i('shield'), i('target'),
       ph('Геодезист с тахеометром на объекте', 'Рекомендуемый размер 1200×900', 'ph--dark'), i('clock'),
       i('home'), i('building'), task_grid(tasks_home), task_grid(tasks_build),
       dir_card('01', 'Частным клиентам', ['Топосъёмка участка', 'Вынос границ', 'Геология участка', 'Технический план'], 'services.html#private', 'Частный участок'),
       dir_card('02', 'Съёмки и координаты', ['Топоплан для проекта', 'Съёмка коммуникаций', 'Лазерное сканирование', 'Пересчёт координат'], 'services.html#survey', 'Съёмка местности'),
       dir_card('03', 'Геодезия для стройки', ['Создание ГРО', 'Разбивочные работы', 'Исполнительная съёмка', 'Сопровождение'], 'services.html#construction', 'Строительная площадка'),
       dir_card('04', 'Инженерные изыскания', ['Геодезические', 'Геологические', 'Геотехнические', 'Гидрогеологические'], 'services.html#research', 'Буровая установка'),
       ARROW, CONTOURS, steps(),
       ph('Команда на объекте', 'Рекомендуемый размер 900×700', 'ph--tall'), ph('Оборудование', '600×800'),
       i('check'), i('check'), i('check'), ARROW, deliver(),
       ph('Фото объекта: мост', '1200×750', 'ph--dark'), ph('Фото объекта: автодорога', '1200×750', 'ph--dark'),
       ph('Фото: газопровод', '800×600', 'ph--dark'), ph('Фото: ЖК', '800×600', 'ph--dark'), ph('Фото: частный дом', '800×600', 'ph--dark'),
       reviews_html, cta_section())

write('index.html', '%s — геодезическая компания в Москве и Московской области' % NAME,
      'Инженерная геодезия, топосъёмка, вынос осей и границ, ГРО, исполнительная съёмка и инженерные изыскания в Москве и МО. Лицензия и допуск СРО.',
      'index', home)

# ====================== УСЛУГИ ======================
def svc(icon, title, text, result, price, unit):
    return '''<article class="svc reveal"><div class="svc__ico">%s</div><h3>%s</h3><p>%s</p>
<div class="svc__result">%s<span>%s</span></div>
<div class="svc__meta"><span class="svc__price">%s</span><a class="link-arrow" href="contacts.html#form">Заказать %s</a></div></article>''' % (i(icon), title, text, i('file'), result, ('Цена ' + unit if price.startswith('—') else 'от %s <small>%s</small>' % (price, unit)), ARROW)

def group(gid, num, title, text, cards):
    return '''<section class="svc-group" id="%s"><div class="container">
  <div class="svc-group__head reveal"><div><div class="eyebrow">%s</div><h2>%s</h2></div><p>%s</p></div>
  <div class="svc-grid">%s</div>
</div></section>''' % (gid, num, title, text, ''.join(cards))

services = page_hero('Услуги', 'Каталог услуг', 'Геодезические работы и инженерные изыскания',
  'Выполняем геодезические работы любой сложности в Москве и Московской области. Выберите услугу или опишите задачу — подскажем, что нужно.',
  '<div class="btn-row" style="margin-top:32px"><a class="btn btn--primary" href="contacts.html#form">Оставить заявку %s</a><a class="btn btn--ghost-light" href="prices.html">Цены</a></div>' % ARROW)
services += '''<nav class="anchor-nav" aria-label="Разделы услуг"><div class="container"><ul>
  <li><a href="#private">Частным клиентам</a></li><li><a href="#survey">Съёмки и координаты</a></li>
  <li><a href="#construction">Геодезия для стройки</a></li><li><a href="#research">Инженерные изыскания</a></li>
  <li><a href="#more">Другие работы</a></li><li><a href="#process">Как мы работаем</a></li></ul></div></nav>'''
services += '<div>'
services += group('private', '01 · Частным клиентам', 'Участок и дом', 'Всё, что нужно владельцу участка: от топосъёмки для проекта до техплана готового дома.', [
  svc('map', 'Топосъёмка участка', 'Топографический план М 1:500 для проекта дома, подключения газа, воды и электричества.', 'Топоплан в DWG и PDF', '2 200 ₽', 'за сотку'),
  svc('fence', 'Вынос границ участка', 'Восстановим границы по сведениям ЕГРН и закрепим поворотные точки межевыми знаками.', 'Акт выноса со схемой привязок', '4 000 ₽', 'за точку'),
  svc('drill', 'Геология участка', 'Бурение скважин, отбор проб, лабораторные испытания грунтов для выбора фундамента.', 'Отчёт с рекомендациями', '11 000 ₽', 'за скважину'),
  svc('home', 'Технический план', 'Техплан дома, бани или гаража для постановки на кадастровый учёт и регистрации права.', 'Техплан в формате XML', '— ₽', 'по запросу'),
  svc('file', 'Ситуационный план', 'План расположения участка для заявки на технологическое подключение к сетям.', 'Ситуационный план', '15 ₽', 'за м²'),
  svc('target', 'Вынос осей дома', 'Перенесём оси фундамента и дома с проекта на участок перед началом стройки.', 'Акт разбивки осей', '8 000 ₽', 'за ось'),
])
services += group('survey', '02 · Съёмки и координаты', 'Съёмки и координаты', 'Топографические, фасадные и подземные съёмки, 3D-сканирование и работа с системами координат.', [
  svc('layers', 'Топоплан для проекта', 'Топосъёмка территорий любой площади: незастроенных, городских, промышленных, линейных объектов.', 'Топоплан М 1:500', '8 000 ₽', 'за га'),
  svc('zap', 'Съёмка коммуникаций', 'Поиск и съёмка подземных сетей трассоискателем, согласование с эксплуатирующими организациями.', 'План сетей, согласования', '8 000 ₽', 'за согласование'),
  svc('scan', 'Лазерное сканирование', 'Наземное 3D-сканирование зданий, помещений и фасадов. Облако точек и 3D-модель.', 'Облако точек, 3D-модель', '25 ₽', 'за м²'),
  svc('building', 'Фасадная съёмка', 'Чертежи и развёртки фасадов, 2D- и 3D-модели для реконструкции и паспорта фасада.', '2D/3D-модель фасада', '25 ₽', 'за м²'),
  svc('compass', 'Пересчёт координат', 'Перевод координат между системами: МСК-50, WGS-84, ПЗ-90.11, СК-42, местные системы.', 'Каталог координат', '500 ₽', 'за точку'),
  svc('satellite', 'Спутниковые измерения GNSS', 'Определение координат и высот пунктов GNSS-приёмниками, постобработка измерений.', 'Каталог координат и высот', '3 500 ₽', 'за точку'),
])
services += group('construction', '03 · Геодезия для стройки', 'Геодезия для строительства', 'Прикладная геодезия на всех этапах — от разбивочной основы до сдачи объекта. Работаем по ППГР и требованиям технадзора.', [
  svc('target', 'Создание ГРО', 'Закладка пунктов геодезической разбивочной основы по нормативам. Проверка ГРО, переданного заказчиком.', 'Отчёт, каталог, схема, акты', '20 000 ₽', 'за репер'),
  svc('crosshair' if 'crosshair' in P else 'target', 'Разбивочные работы', 'Вынос в натуру осей, свай, колонн, пилонов, анкерных болтов и конструктивов по проекту.', 'Акт разбивки, исп. схема', '4 000 ₽', 'за точку'),
  svc('ruler', 'Вынос осей здания', 'Вынос главных и основных осей здания, фундамента, котлована. Перенос осей на монтажный горизонт.', 'Акт выноса осей', '8 000 ₽', 'за ось'),
  svc('file', 'Исполнительная съёмка', 'Контроль построенного по проекту: котлованы, фундаменты, сваи, сети, благоустройство.', 'Исполнительные схемы', '125 ₽', 'за м²'),
  svc('users', 'Сопровождение строительства', 'Геодезист с оборудованием на объекте на весь срок стройки — посменно или вахтой.', 'Полный пакет исп. документации', '35 000 ₽', 'за смену'),
  svc('activity', 'Мониторинг деформаций', 'Наблюдения за осадками, кренами и сдвигами зданий и сооружений по деформационным маркам.', 'Ведомости, итоговый отчёт', '800 ₽', 'за марку'),
])
services += group('research', '04 · Инженерные изыскания', 'Инженерные изыскания', 'Комплекс изысканий для проектирования и прохождения экспертизы. Состав работ — по техническому заданию.', [
  svc('map', 'Геодезические изыскания', 'Инженерно-геодезические изыскания с созданием топоплана и техническим отчётом для экспертизы.', 'Технический отчёт', '8 000 ₽', 'за га'),
  svc('layers', 'Геоподоснова', 'Топографическая основа М 1:500 с согласованием подземных коммуникаций.', 'Геоподоснова', '8 000 ₽', 'за га'),
  svc('drill', 'Геологические изыскания', 'Бурение, полевые и лабораторные исследования грунтов, отчёт для проекта и экспертизы.', 'Технический отчёт', '2 000 ₽', 'за п.м.'),
  svc('mountain', 'Геотехнические изыскания', 'Инженерно-геотехнические изыскания и геотехнический мониторинг для сложных объектов.', 'Отчёт, мониторинг', '—', 'договорная'),
  svc('activity', 'Гидрогеологические изыскания', 'Изучение подземных вод и их влияния на строительство и эксплуатацию объекта.', 'Технический отчёт', '1 800 ₽', 'за п.м.'),
  svc('grid', 'Испытания грунтов', 'Статическое зондирование и штамповые испытания для расчёта оснований и свай.', 'Протоколы испытаний', '8 000 ₽', 'за точку'),
])
services += '''<section class="svc-group" id="more"><div class="container">
  <div class="svc-group__head reveal"><div><div class="eyebrow">05 · Другие работы</div><h2>Ещё услуги</h2></div><p>Специализированные виды работ, которые часто нужны вместе с основными.</p></div>
  <div class="svc-grid">%s</div>
</div></section>''' % ''.join([
  svc('ruler', 'Нивелирование', 'Нивелировка полов и перекрытий, проверка уклонов, передача отметок, нивелирование подкрановых путей.', 'Схема отметок', '40 ₽', 'за м²'),
  svc('file', 'ППГР', 'Проект производства геодезических работ — порядок работ геодезиста для исполнителей СМР.', 'Проект ППГР', '—', 'по ТЗ'),
  svc('shield', 'Контроль от заказчика', 'Независимый геодезический контроль подрядчика от лица заказчика или технадзора.', 'Отчёты о проверках', '—', 'договорная'),
  svc('grid', 'Обмерные работы', 'Обмеры помещений, зданий и фасадов тахеометром для проектирования и реконструкции.', 'Обмерные чертежи', '25 ₽', 'за м²'),
  svc('map', 'Кадастровые работы', 'Межевание, техпланы, схемы расположения участков — совместно с кадастровыми инженерами.', 'Межевой / технический план', '—', 'по запросу'),
  svc('satellite', 'Постобработка GPS', 'Обработка спутниковых измерений от базовых станций и пунктов ГГС.', 'Каталог координат', '3 500 ₽', 'за точку'),
])
services += '</div>'
services += '''<section class="section section--soft" id="process"><div class="container">
  <div class="section-head reveal"><div><div class="eyebrow">Порядок работы</div><h2>Как мы работаем</h2></div><p>Для разовой задачи можно вызвать геодезиста на день. Если стройка идёт месяцами — выгоднее сопровождение с фиксированной ставкой.</p></div>
  %s
</div></section>
<section class="section"><div class="container">
  <div class="section-head reveal"><div><div class="eyebrow">Документы</div><h2>Что вы получите по итогам работ</h2></div><p>Документация оформляется по действующим нормативам и принимается технадзором, проектировщиками и экспертизой.</p></div>
  %s
</div></section>
%s''' % (steps(light=True), deliver(), cta_section('Не нашли свою задачу?', 'Опишите её — инженер подскажет нужный состав работ и назовёт стоимость. Лишнего не предложим.', 'f2'))
write('services.html', 'Услуги — геодезические работы и изыскания | %s' % NAME,
      'Каталог геодезических услуг: топосъёмка, вынос границ и осей, ГРО, исполнительная съёмка, сопровождение строительства, инженерные изыскания.',
      'services', services)

# ====================== ЦЕНЫ ======================
def ptable(bid, title, rows, note=''):
    tr = ''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % r for r in rows)
    n = '<p class="price-block__note">%s</p>' % note if note else ''
    return '''<section class="price-block reveal" id="%s"><div class="price-block__head"><h2>%s</h2><a class="btn btn--outline btn--sm" href="contacts.html#form">%s Рассчитать</a></div>
<div class="table-wrap"><table class="price-table"><thead><tr><th>Вид работ</th><th>Ед.</th><th>Цена</th></tr></thead><tbody>%s</tbody></table></div>%s</section>''' % (bid, title, i('calc'), tr, n)

blocks = [
 ('p-topo', 'Топографическая съёмка', [
   ('Земельный участок физического лица, М 1:500', 'сотка', 'от 2 200 ₽'),
   ('Незастроенная территория', 'га', 'от 8 000 ₽'),
   ('Застроенная территория (город, посёлок)', 'га', 'от 32 000 ₽'),
   ('Промышленная территория', 'га', 'от 52 000 ₽'),
   ('Линейный объект (дорога, мост, ЛЭП)', 'км', 'от 12 000 ₽')], ''),
 ('p-razb', 'Разбивочные работы и вынос осей', [
   ('Разбивка точек по плановым координатам', 'точка', 'от 4 000 ₽'),
   ('Разбивка точек по плановым и высотным координатам', 'точка', 'от 6 000 ₽'),
   ('Вынос границ земельного участка', 'точка', 'от 4 000 ₽'),
   ('Вынос главных осей здания', 'ось', 'от 12 000 ₽'),
   ('Вынос осей фундамента, котлована', 'ось', 'от 8 000 ₽'),
   ('Перенос осей на монтажный горизонт', 'ось', 'от 4 000 ₽'),
   ('Разбивка свайного поля', 'свая', 'от 180 ₽'),
   ('Разбивка колонн, пилонов, перекрытий', 'точка', 'от 200 ₽'),
   ('Вынос красных линий, коммуникаций', 'точка', 'от 4 500 ₽'),
   ('Акт разбивки с печатью организации', 'акт', 'от 2 500 ₽')], ''),
 ('p-smr', 'Сопровождение строительства', [
   ('Геодезист с комплектом оборудования, полевой день', 'день', 'от 35 000 ₽'),
   ('Камеральный день (обработка, чертежи)', 'день', 'от 25 000 ₽'),
   ('Геодезист с оборудованием, 5/2 по 8 часов', 'месяц', 'от 340 000 ₽'),
   ('Геодезист с оборудованием, вахта', 'месяц', 'от 560 000 ₽'),
   ('Геодезист и техник с оборудованием, 5/2', 'месяц', 'от 480 000 ₽'),
   ('Геодезический контроль от заказчика', 'месяц', 'договорная')], 'Транспортные расходы рассчитываются отдельно.'),
 ('p-gro', 'Создание ГРО и закладка пунктов', [
   ('ГРО для строительства зданий в городской черте', 'репер', 'от 20 000 ₽'),
   ('ГРО за городской чертой', 'репер', 'от 35 000 ₽'),
   ('ГРО для дорог, долговременный репер', 'репер', 'от 35 000 ₽'),
   ('Мостовое ГРО, пункт принудительного центрирования', 'пункт', 'от 55 000 ₽'),
   ('Съёмочное обоснование (не менее 6 точек)', 'точка', 'от 12 000 ₽'),
   ('Сезонное освидетельствование пунктов ГРО', 'пункт', 'от 15 000 ₽')], ''),
 ('p-isp', 'Исполнительные съёмки', [
   ('Котлован с расчётом объёмов земляных работ', 'м²', 'от 180 ₽'),
   ('Фундаменты', 'м²', 'от 125 ₽'),
   ('Свайное поле', 'свая', 'от 140 ₽'),
   ('Пилоны', 'точка', 'от 165 ₽'),
   ('Контрольно-исполнительная съёмка газопровода', 'м', 'от 140 ₽'),
   ('Кабельные линии', 'м', 'от 130 ₽'),
   ('Благоустройство', 'м²', 'от 128 ₽')], ''),
 ('p-def', 'Мониторинг деформаций и нивелирование', [
   ('Наблюдение за деформациями зданий', 'марка', 'от 800 ₽'),
   ('Закладка деформационных марок в бетон / кирпич', 'шт.', 'от 2 500 ₽'),
   ('Определение крена труб, мачт, башен (4 пояса)', 'цикл', 'от 45 000 ₽'),
   ('Нивелировка пола, перекрытий', 'м²', 'от 40 ₽'),
   ('Передача отметки на дно котлована', 'точка', 'от 2 000 ₽'),
   ('Нивелирование подкрановых путей', 'м', 'от 900 ₽')], ''),
 ('p-scan', 'Лазерное сканирование, фасады, обмеры', [
   ('Наземное сканирование фасадов и интерьеров', 'м²', 'от 56 ₽'),
   ('Сканирование фасадов (облако точек)', 'м²', 'от 25 ₽'),
   ('2D-модель фасадов', 'м²', 'от 45 ₽'),
   ('3D-модель фасадов', 'м²', 'от 56 ₽'),
   ('Обмеры помещений и зданий', 'м²', 'от 25 ₽')], 'Минимальный объём лазерного сканирования — 60 м², фасадной съёмки — 1000 м².'),
 ('p-gnss', 'GNSS-измерения и пересчёт координат', [
   ('Координаты границ участка (от 4 точек)', 'точка', 'от 5 000 ₽'),
   ('Координаты и высоты пунктов ГРО (от 4 пунктов)', 'пункт', 'от 8 500 ₽'),
   ('Разбивка в RTK-режиме (от 20 точек)', 'точка', 'от 1 000 ₽'),
   ('Постобработка GPS/GNSS-измерений', 'точка', 'от 3 500 ₽'),
   ('Пересчёт WGS-84 ↔ МСК-50', 'точка', 'от 500 ₽'),
   ('Пересчёт для Росавиации / Роснедр', 'точка', 'от 2 000 ₽')], ''),
 ('p-izy', 'Инженерные изыскания', [
   ('Геология участка под частный дом (бурение, лаборатория, отчёт)', 'скважина', 'от 11 000 ₽'),
   ('Инженерно-геологические изыскания для проекта', 'п.м.', 'от 2 000 ₽'),
   ('Статическое зондирование грунтов', 'точка', 'от 8 000 ₽'),
   ('Штамповые испытания грунтов', 'испытание', 'от 20 000 ₽'),
   ('Лабораторные испытания грунтов', 'образец', 'от 2 500 ₽'),
   ('Гидрогеологические изыскания', 'п.м.', 'от 1 800 ₽'),
   ('Согласование коммуникаций с балансодержателем', 'организация', 'от 8 000 ₽'),
   ('Геотехнические изыскания и мониторинг', 'объект', 'договорная')], 'Госпошлины за согласования оплачиваются заказчиком.'),
]
side = ''.join('<li><a href="#%s">%s</a></li>' % (b[0], b[1]) for b in blocks)
tables = ''.join(ptable(*b) for b in blocks)

faq_data = [
 ('Сколько стоит геодезия?', 'Топосъёмка участка — от 2 200 ₽ за сотку, геодезист с оборудованием на объекте — от 35 000 ₽ за полевой день, нивелирование площадки — от 40 ₽ за м². Итог зависит от вида работ и объёма: чем больше площадь или число точек, тем дешевле единица. Точную сумму считаем по кадастровому номеру или проекту.'),
 ('Где действуют эти цены?', 'В Москве и Московской области. Выезд рассчитывается отдельно и зависит от расстояния. В другие регионы выезжаем по согласованию.'),
 ('Применяете ли вы справочник базовых цен (СБЦ)?', 'Цены на сайте рассчитаны ресурсным методом. По запросу подготовим смету по СБЦ с актуальными коэффициентами — это отдельная услуга.'),
 ('Влияет ли объём работ на стоимость?', 'Да. Чем больше площадь съёмки или количество точек, тем ниже цена за единицу. Для крупных объектов и долгосрочного сопровождения действуют индивидуальные условия.'),
 ('Почему цены у разных компаний отличаются в разы?', 'Главное — квалификация геодезиста и качество оборудования. Для частного дома можно выбрать недорогого исполнителя, но на мостах, дорогах и многоэтажных зданиях ошибка выноса осей обходится переделкой конструкций. Выбирайте подрядчика по опыту на объектах той же категории, а не по самой низкой цене.'),
 ('Как быстро вы можете приехать?', 'Обычно — на следующий рабочий день после согласования заявки. Срочный выезд возможен по договорённости.'),
]
faq = '<div class="faq">' + ''.join('<details class="reveal"><summary>%s%s</summary><div><p>%s</p></div></details>' % (q, i('plus'), a) for q, a in faq_data) + '</div>'

prices = page_hero('Цены', 'Прайс-лист', 'Цены на геодезические работы и изыскания',
  'Базовые расценки на основные виды работ в Москве и Московской области. Точную стоимость рассчитаем по вашему объекту — бесплатно.',
  '<div class="btn-row" style="margin-top:32px"><a class="btn btn--primary" href="contacts.html#form">Получить точный расчёт %s</a><a class="btn btn--ghost-light" href="#" title="Добавьте ссылку на файл прайса">%s Скачать прайс (XLSX)</a></div>' % (ARROW, i('download', 'ico')))
prices += '''<section class="section"><div class="container">
<div class="notice">%s<p><strong>Цены указаны «от» и не являются публичной офертой.</strong> Итоговая стоимость зависит от объекта, объёма, удалённости и срочности. Транспортные расходы рассчитываются отдельно. Точную смету составим по ТЗ, проекту или кадастровому номеру.</p></div>
<div class="price-layout">
  <aside class="price-side" aria-label="Разделы прайса"><div class="price-side__title">Разделы</div><ul>%s</ul></aside>
  <div>%s</div>
</div></div></section>
<section class="section section--soft"><div class="container">
  <div class="section-head section-head--center reveal"><div class="eyebrow">Вопросы и ответы</div><h2>Частые вопросы о стоимости</h2></div>
  %s
</div></section>
%s''' % (i('info'), side, tables, faq, cta_section('Рассчитаем стоимость под ваш объект', 'Пришлите кадастровый номер, проект или ТЗ — назовём точную цену и сроки в течение рабочего дня.', 'f3'))
write('prices.html', 'Цены на геодезические работы и изыскания | %s' % NAME,
      'Прайс-лист на геодезические работы в Москве и МО: топосъёмка, разбивка осей, ГРО, исполнительная съёмка, сопровождение, изыскания.',
      'prices', prices)

# ====================== О КОМПАНИИ ======================
about = page_hero('О компании', 'О компании', 'Инженерно-геодезическая компания с полевым опытом',
  'Работаем в Москве и Московской области более 12 лет. Небольшая постоянная команда профессионалов, которые отвечают за каждый миллиметр.')
about += '''<section class="section"><div class="container"><div class="split">
  <div class="reveal">
    <div class="eyebrow">Кто мы</div>
    <h2>Геодезия, которой можно доверить сложный объект</h2>
    <p>%s — инженерно-геодезическая компания из Москвы. Основатель и руководитель — инженер-геодезист по образованию: учился, проходил практику и много лет работал в поле. Этот опыт помогает нам подбирать в команду опытных геодезистов и держать высокую планку качества.</p>
    <p>Основная работа — объекты сложных категорий: мосты, автодороги, железные дороги, газопроводы, аэропорты. Мы любим их за техническую сложность и требования к миллиметровой точности. При этом с удовольствием берёмся и за обычный участок под дом.</p>
    <div class="quote-box">«Не скрываем стоимость услуг, не торгуемся и не предлагаем лишнего — только то, что действительно нужно для задачи».</div>
    <p style="color:var(--muted)">— %s, генеральный директор</p>
  </div>
  <div class="split__media reveal">%s</div>
</div></div></section>

<section class="stats" style="border-top:1px solid var(--line)"><div class="container"><div class="stats__grid">
  <div class="stat"><div class="stat__num">2012</div><div class="stat__label">год основания компании</div></div>
  <div class="stat"><div class="stat__num">8–10</div><div class="stat__label">специалистов в постоянной команде</div></div>
  <div class="stat"><div class="stat__num">1500<sup>+</sup></div><div class="stat__label">выполненных объектов</div></div>
  <div class="stat"><div class="stat__num">ISO</div><div class="stat__label">система менеджмента качества 9001</div></div>
</div></div></section>

<section class="section section--soft"><div class="container">
  <div class="section-head reveal"><div><div class="eyebrow">Принципы</div><h2>Мы сегодня — это</h2></div><p>Три вещи, на которых держится каждая наша работа — от одной точки выноса до многомесячного сопровождения.</p></div>
  <div class="values reveal">
    <div class="value"><div class="value__ico">%s</div><h3>Техническая база</h3><p>Квалифицированные инженеры, современное поверенное оборудование и строгое соблюдение требований к точности измерений.</p></div>
    <div class="value"><div class="value__ico">%s</div><h3>Точность и стандарты</h3><p>Исключительное качество и надёжность результата. Точный расчёт затрат на проект без скрытых платежей.</p></div>
    <div class="value"><div class="value__ico">%s</div><h3>Опыт и экспертиза</h3><p>Знаем дело в тонкостях, выполняем работы разной сложности в сжатые сроки и дорожим своей репутацией.</p></div>
  </div>
</div></section>

<section class="section section--dark">%s<div class="container" style="position:relative"><div class="split">
  <div class="reveal">
    <div class="eyebrow">История</div>
    <h2>Путь компании</h2>
    <p>От небольшой полевой бригады — до организации с лицензией федерального уровня и допуском к особо опасным и технически сложным объектам.</p>
  </div>
  <ol class="timeline reveal">
    <li><span class="timeline__year">2012</span><h3>Основание компании</h3><p>Первые объекты: топосъёмка и разбивочные работы в Московской области.</p></li>
    <li><span class="timeline__year">2015</span><h3>Допуск СРО и ISO 9001</h3><p>Вступление в СРО изыскателей, сертификация системы качества.</p></li>
    <li><span class="timeline__year">2017</span><h3>Государственная лицензия</h3><p>Лицензия на геодезические работы федерального значения.</p></li>
    <li><span class="timeline__year">Сегодня</span><h3>Сложные объекты</h3><p>Мосты, автодороги, газопроводы, аэропорты. Цель — атомная энергетика.</p></li>
  </ol>
</div></div></section>

<section class="section" id="licenses"><div class="container">
  <div class="section-head reveal"><div><div class="eyebrow">Документы</div><h2>Лицензия и допуск СРО</h2></div><p>Уровень допуска позволяет нам работать на особо опасных и технически сложных объектах. Оригиналы документов предоставляем по запросу.</p></div>
  <div class="docs-grid">
    <div class="doc-card reveal">%s<h3>Лицензия на геодезические работы</h3><p>Федерального значения</p></div>
    <div class="doc-card reveal">%s<h3>Выписка из реестра СРО</h3><p>Инженерные изыскания</p></div>
    <div class="doc-card reveal">%s<h3>Сертификат ISO 9001</h3><p>Система менеджмента качества</p></div>
    <div class="doc-card reveal">%s<h3>Свидетельства о поверке</h3><p>Геодезическое оборудование</p></div>
  </div>
</div></section>

<section class="section section--soft" id="team"><div class="container">
  <div class="section-head reveal"><div><div class="eyebrow">Команда</div><h2>Люди, которые выходят на ваш объект</h2></div><p>Небольшая постоянная команда: каждый специалист прошёл полевую практику на сложных объектах.</p></div>
  <div class="team-grid">
    <div class="member reveal">%s<h3>Имя Фамилия</h3><p>Генеральный директор, инженер-геодезист</p></div>
    <div class="member reveal">%s<h3>Имя Фамилия</h3><p>Главный инженер</p></div>
    <div class="member reveal">%s<h3>Имя Фамилия</h3><p>Ведущий геодезист</p></div>
    <div class="member reveal">%s<h3>Имя Фамилия</h3><p>Инженер-геолог</p></div>
  </div>
</div></section>

<section class="section"><div class="container">
  <div class="section-head reveal"><div><div class="eyebrow">Оборудование</div><h2>Собственный парк приборов</h2></div><p>Всё оборудование проходит ежегодную метрологическую поверку. Укажите здесь модели ваших приборов.</p></div>
  <div class="equip">
    <div class="equip__item reveal"><h3>Электронные тахеометры</h3><p>Разбивочные работы, топографическая и исполнительная съёмка.</p></div>
    <div class="equip__item reveal"><h3>GNSS-приёмники</h3><p>Спутниковые измерения в режимах RTK и статика.</p></div>
    <div class="equip__item reveal"><h3>Цифровые нивелиры</h3><p>Высокоточное нивелирование и мониторинг осадок.</p></div>
    <div class="equip__item reveal"><h3>3D-лазерный сканер</h3><p>Обмеры, фасады, BIM-модели существующих зданий.</p></div>
  </div>
</div></section>

<section class="section section--tint"><div class="container"><div class="split">
  <div class="reveal"><div class="eyebrow">Вакансии</div><h2>Хотите к нам в команду?</h2><p class="lead">Ищем опытных геодезистов, которые любят сложные задачи и ценят точность. Расскажите о себе — мы ответим.</p>
  <div class="btn-row"><a class="btn btn--primary" href="mailto:%s">Отправить резюме %s</a></div></div>
  <div class="split__media reveal">%s</div>
</div></div></section>
%s''' % (NAME, T('Имя Фамилия'), ph('Фото руководителя / офиса', '900×1100', 'ph--tall'),
         i('tool'), i('target'), i('award'), CONTOURS,
         ph('Скан лицензии', '600×800', 'ph--doc', 'file'), ph('Скан выписки СРО', '600×800', 'ph--doc', 'file'),
         ph('Скан сертификата', '600×800', 'ph--doc', 'file'), ph('Скан свидетельства', '600×800', 'ph--doc', 'file'),
         ph('Фото сотрудника', '800×1000', '', 'user'), ph('Фото сотрудника', '800×1000', '', 'user'),
         ph('Фото сотрудника', '800×1000', '', 'user'), ph('Фото сотрудника', '800×1000', '', 'user'),
         EMAIL, ARROW, ph('Команда в поле', '1200×675', 'ph--wide'),
         cta_section('Требуется консультация?', 'Задайте вопрос практикующему инженеру. Подскажем решение, состав работ и ориентировочную стоимость — бесплатно.', 'f4'))
write('about.html', 'О компании | %s' % NAME,
      'Инженерно-геодезическая компания в Москве: опыт, лицензия на геодезические работы, допуск СРО, команда и оборудование.',
      'about', about)

# ====================== КОНТАКТЫ ======================
contacts = page_hero('Контакты', 'Контакты', 'Свяжитесь с нами',
  'Позвоните, напишите в мессенджер или оставьте заявку — инженер ответит на вопросы и рассчитает стоимость работ.')
contacts += '''<section class="section"><div class="container">
  <div class="contact-grid">
    <div class="contact-card reveal"><div class="svc__ico">%s</div><small>Телефон</small><a class="big" href="%s">%s</a><p>%s</p></div>
    <div class="contact-card reveal"><div class="svc__ico">%s</div><small>Электронная почта</small><a class="big" href="mailto:%s">%s</a><p>Для ТЗ, проектов и документов</p></div>
    <div class="contact-card reveal"><div class="svc__ico">%s</div><small>Мессенджеры</small><b class="big">Пишите в любое время</b>
      <div class="messengers"><a class="btn btn--outline btn--sm" href="#">Telegram</a><a class="btn btn--outline btn--sm" href="#">MAX</a><a class="btn btn--outline btn--sm" href="#">WhatsApp</a></div></div>
    <div class="contact-card reveal"><div class="svc__ico">%s</div><small>Офис</small><b class="big">%s</b><p>Приём по предварительной договорённости</p></div>
  </div>
  <div class="split" style="align-items:start">
    <div class="reveal">%s<p style="font-size:.9rem;color:var(--muted);margin-top:12px">Вставьте сюда код карты из Яндекс.Карт или Google Maps (конструктор карт → «Получить код»).</p></div>
    <div class="reveal">%s</div>
  </div>
</div></section>

<section class="section section--soft"><div class="container"><div class="split" style="align-items:start">
  <div class="reveal">
    <div class="eyebrow">Реквизиты</div>
    <h2>Реквизиты компании</h2>
    <p class="lead">Работаем по договору с физическими и юридическими лицами. Оплата по безналичному расчёту, закрывающие документы — в полном объёме.</p>
    <a class="btn btn--outline" href="#">%s Скачать реквизиты (PDF)</a>
  </div>
  <div class="reveal"><table class="req-table">
    <tr><th>Полное наименование</th><td>Общество с ограниченной ответственностью «%s»</td></tr>
    <tr><th>Юридический адрес</th><td>%s</td></tr>
    <tr><th>Почтовый адрес</th><td>%s</td></tr>
    <tr><th>ИНН / КПП</th><td>%s / %s</td></tr>
    <tr><th>ОГРН</th><td>%s</td></tr>
    <tr><th>Расчётный счёт</th><td>%s</td></tr>
    <tr><th>Банк</th><td>%s</td></tr>
    <tr><th>БИК / Корр. счёт</th><td>%s / %s</td></tr>
    <tr><th>Генеральный директор</th><td>%s</td></tr>
  </table></div>
</div></div></section>

<section class="section"><div class="container">
  <div class="section-head section-head--center reveal"><div class="eyebrow">Как добраться</div><h2>Выезжаем по всей Москве и области</h2><p>Геодезист приезжает на объект — в офис приходить не нужно. Документы отправим по почте или курьером, оригиналы — по договорённости.</p></div>
  %s
</div></section>''' % (i('phone'), PHONE_HREF, PHONE, HOURS, i('mail'), EMAIL, EMAIL, i('chat'), i('pin'), T('Адрес офиса'),
         ph('Место для карты', 'Яндекс.Карты / Google Maps', 'ph--map', 'map'),
         lead_form('Оставить заявку', 'Заполните форму — перезвоним в течение рабочего дня и рассчитаем стоимость.', 'f5'),
         i('download', 'ico'), NAME, T('индекс, город, улица, дом, офис'), T('индекс, город, улица, дом, офис'),
         T('0000000000'), T('000000000'), T('0000000000000'), T('00000000000000000000'), T('Наименование банка'),
         T('000000000'), T('00000000000000000000'), T('Фамилия Имя Отчество'), steps(light=True))
write('contacts.html', 'Контакты | %s' % NAME,
      'Контакты геодезической компании: телефон, почта, мессенджеры, адрес офиса и реквизиты. Заявка на расчёт стоимости.',
      'contacts', contacts)
# ====================== ПОЛИТИКА КОНФИДЕНЦИАЛЬНОСТИ ======================
OPERATOR = 'ООО «%s» (ИНН %s, ОГРН %s), адрес: %s' % (NAME, T('0000000000'), T('0000000000000'), T('юридический адрес'))
privacy = page_hero('Политика конфиденциальности', 'Документ', 'Политика в отношении обработки персональных данных',
  'Как мы собираем, используем и защищаем персональные данные посетителей сайта в соответствии с Федеральным законом № 152-ФЗ «О персональных данных».')
privacy += '''<section class="section"><div class="container"><article class="legal">
<p class="legal__date">Редакция от %s</p>

<h2>1. Общие положения</h2>
<p>1.1. Настоящая Политика определяет порядок обработки персональных данных и меры по обеспечению их безопасности, принимаемые оператором — %s (далее — Оператор).</p>
<p>1.2. Политика применяется ко всей информации, которую Оператор может получить о посетителях сайта %s (далее — Сайт).</p>
<p>1.3. Отправляя заявку через форму на Сайте, пользователь подтверждает согласие с настоящей Политикой и даёт согласие на обработку своих персональных данных.</p>

<h2>2. Какие данные мы обрабатываем</h2>
<ul>
  <li>имя;</li>
  <li>номер телефона;</li>
  <li>сведения, которые пользователь сам указал в комментарии к заявке (адрес объекта, кадастровый номер и т. п.);</li>
  <li>технические данные: IP-адрес, сведения о браузере, файлы cookie — в объёме, необходимом для работы Сайта и сервисов веб-аналитики.</li>
</ul>
<p>Оператор не обрабатывает специальные категории персональных данных и биометрические данные.</p>

<h2>3. Цели обработки</h2>
<ul>
  <li>обработка заявок, обратная связь с пользователем, консультации и расчёт стоимости работ;</li>
  <li>заключение и исполнение договоров на выполнение работ;</li>
  <li>улучшение работы Сайта.</li>
</ul>

<h2>4. Правовые основания</h2>
<p>Обработка осуществляется на основании согласия субъекта персональных данных (п. 1 ч. 1 ст. 6 152-ФЗ), а также для заключения и исполнения договора, стороной которого является субъект (п. 5 ч. 1 ст. 6 152-ФЗ).</p>

<h2>5. Порядок и сроки обработки</h2>
<p>5.1. Оператор осуществляет сбор, запись, систематизацию, накопление, хранение, уточнение, использование, удаление и уничтожение персональных данных с использованием средств автоматизации и без них.</p>
<p>5.2. Запись и хранение персональных данных граждан РФ осуществляются с использованием баз данных, находящихся на территории Российской Федерации.</p>
<p>5.3. Данные хранятся не дольше, чем этого требуют цели обработки, — до достижения целей либо до отзыва согласия, если иное не предусмотрено законом.</p>
<p>5.4. Оператор не передаёт персональные данные третьим лицам, кроме случаев, предусмотренных законодательством РФ.</p>

<h2>6. Защита данных</h2>
<p>Оператор принимает правовые, организационные и технические меры для защиты персональных данных от неправомерного доступа, уничтожения, изменения, блокирования, копирования и распространения.</p>

<h2>7. Права пользователя</h2>
<p>Пользователь вправе получить информацию об обработке своих данных, потребовать их уточнения, блокирования или уничтожения, а также отозвать согласие, направив запрос на почту <a href="mailto:%s">%s</a> или по адресу Оператора. Оператор рассматривает обращение в течение 10 рабочих дней.</p>

<h2>8. Файлы cookie</h2>
<p>Сайт может использовать файлы cookie и сервисы веб-аналитики (например, Яндекс Метрику). Пользователь может отключить cookie в настройках браузера; при этом часть функций Сайта может работать некорректно.</p>

<h2>9. Заключительные положения</h2>
<p>Оператор вправе вносить изменения в Политику. Новая редакция вступает в силу с момента размещения на Сайте. Действующая редакция всегда доступна на этой странице.</p>
<p>Контакты Оператора: %s, <a href="%s">%s</a>, <a href="mailto:%s">%s</a>.</p>
</article></div></section>''' % (T('дд.мм.гггг'), OPERATOR, T('адрес-сайта.ru'), EMAIL, EMAIL, ADDRESS, PHONE_HREF, PHONE, EMAIL, EMAIL)
write('privacy.html', 'Политика конфиденциальности | %s' % NAME,
      'Политика в отношении обработки персональных данных посетителей сайта (152-ФЗ).',
      'privacy', privacy)
print('ok')
