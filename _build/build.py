import json, os, sys

ROOT = sys.argv[1]
V = "20261221a"
SITE = "https://takwatech.com"
EMAIL = "taqwatech.apps@gmail.com"
PLAY = "https://play.google.com/store/apps/details?id=com.taqwatech.dokanhisab"
DOKAN_PRIV = "https://arishahumasha-design.github.io/dokanhisab-privacy/"


def t(en, bn):
    return f'<span class="en">{en}</span><span class="bn">{bn}</span>'


def svg(paths, extra=""):
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{extra}>{paths}</svg>')


I = {
    "arrow": svg('<path d="M5 12h14M13 6l6 6-6 6"/>', ' class="arrow"'),
    "arrow_l": svg('<path d="M19 12H5M11 6l-6 6 6 6"/>'),
    "arrow_r": svg('<path d="M5 12h14M13 6l6 6-6 6"/>'),
    "ne": svg('<path d="M7 17 17 7M8 7h9v9"/>'),
    "mail": svg('<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m4 7 8 6 8-6"/>'),
    "check": svg('<path d="M5 12.5l4.5 4.5L19 7.5"/>'),
    "lock": svg('<rect x="5" y="11" width="14" height="10" rx="2.5"/><path d="M8 11V7.5a4 4 0 0 1 8 0V11"/>'),
    "offline": svg('<path d="M3 3l18 18"/><path d="M8.5 16.4a5 5 0 0 1 6.2-.6"/><path d="M5 12.6a10 10 0 0 1 4.6-2.5"/><path d="M19 12.6a10 10 0 0 0-2.6-1.8"/><path d="M2 8.8a15 15 0 0 1 3.8-2.4"/><path d="M22 8.8A15 15 0 0 0 11 5.1"/><path d="M12 20h.01"/>'),
    "pen": svg('<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4Z"/>'),
    "phone": svg('<rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><path d="M11 18h2"/>'),
    "web": svg('<rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="M3 9h18M6.5 6.5h.01M9 6.5h.01"/>'),
    "tool": svg('<rect x="3.5" y="3.5" width="7" height="7" rx="1.8"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.8"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.8"/><path d="M17 13.5v7M13.5 17h7"/>'),
    "plus": svg('<path d="M12 5v14M5 12h14"/>'),
    "shield": svg('<path d="M12 3l7.5 3v5.5c0 4.6-3.2 8.3-7.5 9.5-4.3-1.2-7.5-4.9-7.5-9.5V6Z"/><path d="m9 12 2 2 4-4"/>'),
    "pin": svg('<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11Z"/><circle cx="12" cy="10" r="2.3"/>'),
}
PLAY_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" '
             'd="M5.2 3.1c-.3.2-.4.6-.4 1v15.8c0 .4.1.8.4 1l8.9-8.9Zm10 7.8L6.9 2.6l10.5 6Zm2.6 1.5-1.9-1.1-2.2 2.2 2.2 2.2 1.9-1.1c.9-.5.9-1.7 0-2.2ZM6.9 21.4l8.3-8.3 2.2 2.2Z"/></svg>')

DH = {"icon": "/assets/img/dokanhisab/icon.svg", "url": "/apps/dokan-hisab/"}
BM = {"icon": "/assets/img/bornomala/icon.svg", "url": "/apps/bornomala/"}


def img(src, w, h, alt, cls="", lazy=True, alt_bn=None, prio=False):
    a = f' alt="{alt}"'
    if alt_bn:
        a += f' data-alt-en="{alt}" data-alt-bn="{alt_bn}"'
    c = f' class="{cls}"' if cls else ""
    l = ' loading="lazy" decoding="async"' if lazy else (' fetchpriority="high"' if prio else "")
    return f'<img src="{src}" width="{w}" height="{h}"{a}{c}{l}>'


def dshot(name, alt_en, alt_bn, lazy=True, prio=False):
    """Dokan Hisab screenshot in both languages; CSS shows the one matching the page language."""
    return (img(f"/assets/img/dokanhisab/{name}-en.webp", 480, 960, alt_en, "en", lazy, prio=prio) +
            img(f"/assets/img/dokanhisab/{name}-bn.webp", 480, 960, alt_bn, "bn", lazy, prio=prio))


def bshot(name, alt_en, alt_bn, lazy=True):
    return img(f"/assets/img/bornomala/{name}.webp", 480, 1037, alt_en, "", lazy, alt_bn=alt_bn)


def phone(inner, cls=""):
    return f'<div class="phone {cls}">{inner}</div>'


HEAD_SCRIPT = ("<script>(function(){var d=document.documentElement,l;try{l=localStorage.getItem('lang')}catch(e){}"
               "if(l!=='en'&&l!=='bn'){l=((navigator.languages&&navigator.languages[0])||navigator.language||'').toLowerCase().indexOf('bn')===0?'bn':'en'}"
               "d.lang=l;var t=d.getAttribute('data-title-'+l);if(t)document.title=t;d.className+=' js'})();</script>")


def head(title_en, title_bn, desc, path, body_cls="", og_image=None, jsonld=None, noindex=False):
    url = SITE + path
    ld = ""
    if jsonld:
        ld = '<script type="application/ld+json">' + json.dumps(jsonld, ensure_ascii=False, separators=(",", ":")) + "</script>\n"
    og_img = ""
    if og_image:
        og_img = f'<meta property="og:image" content="{SITE}{og_image}">\n'
    robots = '<meta name="robots" content="noindex">\n' if noindex else ""
    canon = "" if noindex else f'<link rel="canonical" href="{url}">\n'
    return f'''<!doctype html>
<html lang="en" data-title-en="{title_en}" data-title-bn="{title_bn}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title_en}</title>
{HEAD_SCRIPT}
<meta name="description" content="{desc}">
{robots}{canon}<meta name="theme-color" content="#fbfbf9">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Taqwa Tech">
<meta property="og:title" content="{title_en}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="en_US">
<meta property="og:locale:alternate" content="bn_BD">
{og_img}<meta name="twitter:card" content="summary">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/site.css?v={V}">
{ld}</head>
<body class="{body_cls}">
<a class="skip" href="#main">{t("Skip to content", "মূল অংশে যান")}</a>
'''


def header(active=""):
    def cur(k):
        return ' aria-current="page"' if active == k else ""
    return f'''<header class="site-header">
  <div class="wrap nav">
    <a class="brand" href="/" aria-label="Taqwa Tech — home">
      <img src="/assets/logo.svg" width="30" height="30" alt="">
      <span class="brand-name">{t("Taqwa Tech", "তাকওয়া টেক")}</span>
    </a>
    <nav aria-label="Main">
      <ul class="nav-links">
        <li><a href="/#apps"{cur("apps")}>{t("Apps", "অ্যাপস")}</a></li>
        <li><a href="/about/"{cur("about")}>{t("About", "পরিচিতি")}</a></li>
        <li><a href="/#contact">{t("Contact", "যোগাযোগ")}</a></li>
      </ul>
    </nav>
    <button class="lang" type="button" data-lang-toggle aria-label="Language: English / বাংলা" title="English / বাংলা">
      <span data-l="en" lang="en">EN</span><span data-l="bn" lang="bn">বাং</span>
    </button>
  </div>
</header>
'''


def footer():
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-brand">
        <a class="brand" href="/"><img src="/assets/logo.svg" width="30" height="30" alt=""><span>{t("Taqwa Tech Online Center", "তাকওয়া টেক অনলাইন সেন্টার")}</span></a>
        <p>{t("Bengali-first Android apps and web tools, made in Shariatpur, Bangladesh.", "বাংলাকে প্রাধান্য দিয়ে তৈরি অ্যান্ড্রয়েড অ্যাপ ও ওয়েব টুল — শরীয়তপুর, বাংলাদেশ থেকে।")}</p>
      </div>
      <div class="foot-col">
        <h2>{t("Apps", "অ্যাপস")}</h2>
        <ul>
          <li><a href="{DH["url"]}">{t("Dokan Hisab", "দোকান হিসাব")}</a></li>
          <li><a href="{BM["url"]}">{t("Bornomala", "বর্ণমালা শিখি")}</a></li>
        </ul>
      </div>
      <div class="foot-col">
        <h2>{t("Studio", "স্টুডিও")}</h2>
        <ul>
          <li><a href="/about/">{t("About", "পরিচিতি")}</a></li>
          <li><a href="/#contact">{t("Contact", "যোগাযোগ")}</a></li>
          <li><a href="mailto:{EMAIL}">{t("Email", "ইমেইল")}</a></li>
        </ul>
      </div>
      <div class="foot-col">
        <h2>{t("Privacy", "গোপনীয়তা")}</h2>
        <ul>
          <li><a href="{DOKAN_PRIV}" rel="noopener">{t("Dokan Hisab privacy", "দোকান হিসাব — গোপনীয়তা")}</a></li>
          <li><a href="/bornomala/privacy/">{t("Bornomala privacy", "বর্ণমালা — গোপনীয়তা")}</a></li>
        </ul>
      </div>
    </div>
    <div class="foot-bottom">
      <span>{t("© 2026 Taqwa Tech Online Center", "© ২০২৬ তাকওয়া টেক অনলাইন সেন্টার")}</span>
      <span>{t("No cookies. No tracking.", "কোনো কুকি নেই, কোনো ট্র্যাকিং নেই।")}</span>
    </div>
  </div>
</footer>
<script src="/assets/site.js?v={V}" defer></script>
</body>
</html>
'''


def mailto(subject):
    return f"mailto:{EMAIL}?subject=" + subject.replace(" ", "%20")


# ---------------------------------------------------------------- shared blocks

PRINCIPLES = [
    ('<span class="glyph">অ</span>', "Bengali first", "বাংলা আগে",
     "Every screen is written for Bangla readers first, in plain everyday language, with English where it helps.",
     "প্রতিটি স্ক্রিন আগে বাংলা পাঠকের কথা ভেবে, সহজ চলতি ভাষায় লেখা — দরকার হলে পাশে ইংরেজিও থাকে।"),
    (I["lock"], "Private by default", "গোপনীয়তা শুরু থেকেই",
     "No sign-up and no account. What you enter stays on your phone.",
     "সাইন-আপ নেই, অ্যাকাউন্ট নেই। আপনি যা লেখেন, তা থাকে আপনার ফোনেই।"),
    (I["offline"], "Works offline", "ইন্টারনেট ছাড়াই চলে",
     "My apps don't even ask for internet permission, so they work anywhere — in the shop or at home.",
     "আমার অ্যাপগুলো ইন্টারনেটের অনুমতিই চায় না — তাই দোকানে হোক বা বাসায়, সব জায়গায় চলে।"),
    (I["pen"], "Made by hand", "নিজের হাতে তৈরি",
     "I design, write and publish every app myself, so every detail has someone who answers for it.",
     "প্রতিটি অ্যাপ আমি নিজেই ডিজাইন করি, কোড লিখি ও প্রকাশ করি — তাই প্রতিটি খুঁটিনাটির দায়িত্ব আমার।"),
]


def principles_block():
    items = "".join(
        f'<div class="principle reveal"><div class="ico">{ic}</div><h3 class="h3">{t(a, b)}</h3><p>{t(c, d)}</p></div>'
        for ic, a, b, c, d in PRINCIPLES)
    return f'<div class="principles">{items}</div>'


def contact_block():
    return f'''<section class="section" id="contact" aria-labelledby="contact-title">
  <div class="wrap">
    <div class="contact reveal">
      <div class="contact-grid">
        <span class="eyebrow">{t("Contact", "যোগাযোগ")}</span>
        <h2 class="h2" id="contact-title">{t("Questions, feedback or an idea? Write to me.", "প্রশ্ন, মতামত বা নতুন কোনো আইডিয়া? লিখে জানান।")}</h2>
        <p>{t("Feedback on the apps is always welcome — it is how they get better.", "অ্যাপ নিয়ে আপনার মতামত সবসময় স্বাগত — এভাবেই অ্যাপগুলো আরও ভালো হয়।")}</p>
        <a class="mail" href="mailto:{EMAIL}">{EMAIL} {I["ne"]}</a>
        <p class="addr">{t("Taqwa Tech Online Center · Shariatpur, Bangladesh", "তাকওয়া টেক অনলাইন সেন্টার · শরীয়তপুর, বাংলাদেশ")}</p>
      </div>
    </div>
  </div>
</section>
'''


def other_app_card(which):
    if which == "bm":
        icon, url, name, pitch = BM["icon"], BM["url"], t("Bornomala", "বর্ণমালা শিখি"), t(
            "Bangla, Arabic and numbers for little learners — listen, look, trace, then play.",
            "ছোটদের জন্য বাংলা, আরবি আর সংখ্যা — শোনো, দেখো, আঙুলে লেখো, তারপর খেলো।")
        cls, status = "t-born", f'<span class="pill"><span class="dot soon"></span>{t("Coming soon", "শিগগিরই আসছে")}</span>'
        link = t("View Bornomala", "বর্ণমালা শিখি দেখুন")
    else:
        icon, url, name, pitch = DH["icon"], DH["url"], t("Dokan Hisab", "দোকান হিসাব"), t(
            "A simple notebook for a small shop — sales, dues, stock and expenses, on your phone.",
            "ছোট দোকানের সহজ হিসাবের খাতা — বিক্রি, বাকি, স্টক আর খরচ, ফোনেই।")
        cls, status = "t-dokan", f'<span class="pill"><span class="dot"></span>{t("Live on Google Play", "গুগল প্লে-তে আছে")}</span>'
        link = t("View Dokan Hisab", "দোকান হিসাব দেখুন")
    return f'''<div class="card other {cls} reveal">
  <div class="row"><img class="app-icon" src="{icon}" width="52" height="52" alt="" loading="lazy">{status}</div>
  <h3 class="h3">{name}</h3>
  <p>{pitch}</p>
  <a class="text-link" href="{url}">{link} {I["arrow_r"]}</a>
</div>'''


def facts(rows):
    return '<dl class="facts reveal">' + "".join(
        f'<div class="fact"><dt>{t(a, b)}</dt><dd>{t(c, d)}</dd></div>' for a, b, c, d in rows) + "</dl>"


def features(items, wide=()):
    out = []
    for i, (a, b, c, d) in enumerate(items, 1):
        w = " wide" if i in wide else ""
        out.append(f'<div class="feature{w} reveal"><span class="n">{i:02d}</span><h3 class="h3">{t(a, b)}</h3><p>{t(c, d)}</p></div>')
    return '<div class="features">' + "".join(out) + "</div>"


def gallery(gid, shots):
    figs = "".join(
        f'<li><figure class="shot">{phone(im, "sm")}<figcaption><b>{t(a, b)}</b><span class="d">{t(c, d)}</span></figcaption></figure></li>'
        for im, a, b, c, d in shots)
    return f'''<div class="gallery-head">
      <div class="section-head">
        <span class="eyebrow">{t("Screenshots", "স্ক্রিনশট")}</span>
        <h2 class="h2" id="shots-title">{t("A look inside", "ভেতরে এক নজর")}</h2>
      </div>
      <div class="g-nav">
        <button type="button" data-gprev="{gid}" aria-label="Previous screenshots" data-label-en="Previous screenshots" data-label-bn="আগের স্ক্রিনশট">{I["arrow_l"]}</button>
        <button type="button" data-gnext="{gid}" aria-label="Next screenshots" data-label-en="Next screenshots" data-label-bn="পরের স্ক্রিনশট">{I["arrow_r"]}</button>
      </div>
    </div>
    <ul class="gallery" data-gallery="{gid}" tabindex="0" aria-label="Screenshots" data-label-en="Screenshots" data-label-bn="স্ক্রিনশট">{figs}</ul>'''


def faq(items):
    return '<div class="faq">' + "".join(
        f'<details><summary>{t(q, qb)}<span class="pm" aria-hidden="true"></span></summary><div class="ans"><p>{t(a, ab)}</p></div></details>'
        for q, qb, a, ab in items) + "</div>"


def crumbs(name_en, name_bn, mid=None):
    m = ""
    if mid:
        m = f'<li><a href="{mid[0]}">{t(mid[1], mid[2])}</a></li>'
    return f'''<nav class="crumbs wrap" aria-label="Breadcrumb"><ol>
  <li><a href="/#apps">{t("All apps", "সব অ্যাপ")}</a></li>{m}
  <li><span aria-current="page">{t(name_en, name_bn)}</span></li>
</ol></nav>'''


def write(rel, html):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)


ORG = {"@type": "Organization", "name": "Taqwa Tech Online Center", "alternateName": "তাকওয়া টেক অনলাইন সেন্টার",
       "url": SITE + "/", "email": EMAIL}

# ---------------------------------------------------------------- HOME

home_ld = {
    "@context": "https://schema.org",
    "@graph": [
        {**ORG, "@id": SITE + "/#org", "logo": SITE + "/assets/logo.svg",
         "address": {"@type": "PostalAddress", "addressLocality": "Shariatpur", "addressCountry": "BD"},
         "founder": {"@id": SITE + "/#founder"}},
        {"@type": "Person", "@id": SITE + "/#founder", "name": "Md Ibrahim Howlader",
         "alternateName": "মো. ইব্রাহিম হাওলাদার", "jobTitle": "Founder & Android developer",
         "worksFor": {"@id": SITE + "/#org"}},
        {"@type": "WebSite", "url": SITE + "/", "name": "Taqwa Tech", "inLanguage": ["en", "bn"],
         "publisher": {"@id": SITE + "/#org"}},
    ],
}

home = head("Taqwa Tech — Bengali-first Android apps by Md Ibrahim Howlader",
            "তাকওয়া টেক — মো. ইব্রাহিম হাওলাদারের বাংলা অ্যান্ড্রয়েড অ্যাপ",
            "Taqwa Tech Online Center is the studio of Md Ibrahim Howlader, an independent Android developer in Shariatpur, Bangladesh, building simple, private, Bengali-first apps like Dokan Hisab and Bornomala.",
            "/", jsonld=home_ld) + header()

home += f'''<main id="main">
<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <span class="pill"><span class="dot"></span>{t("Independent Android developer · Shariatpur, Bangladesh", "স্বাধীন অ্যান্ড্রয়েড ডেভেলপার · শরীয়তপুর, বাংলাদেশ")}</span>
      <h1 class="display">{t('Simple, honest apps for everyday life — <span class="grad">in Bangla.</span>', 'প্রতিদিনের কাজের জন্য সহজ, নির্ভরযোগ্য অ্যাপ — <span class="grad">বাংলায়।</span>')}</h1>
      <p class="lead">{t("I’m Md Ibrahim Howlader, founder of Taqwa Tech Online Center. I design, write and publish every app myself — Bengali-first, private by default, and made to work without the internet.",
                         "আমি মো. ইব্রাহিম হাওলাদার, তাকওয়া টেক অনলাইন সেন্টারের প্রতিষ্ঠাতা। প্রতিটি অ্যাপ আমি নিজেই ডিজাইন করি, কোড লিখি আর প্রকাশ করি — বাংলাকে প্রাধান্য দিয়ে, আপনার তথ্য আপনার ফোনেই রেখে, ইন্টারনেট ছাড়াই চলার মতো করে।")}</p>
      <div class="btns">
        <a class="btn btn-primary" href="#apps">{t("See the apps", "অ্যাপগুলো দেখুন")} {I["arrow"]}</a>
        <a class="btn btn-ghost" href="mailto:{EMAIL}">{I["mail"]} {t("Email me", "ইমেইল করুন")}</a>
      </div>
      <ul class="hero-meta">
        <li>{I["check"]}{t("No sign-up", "সাইন-আপ লাগে না")}</li>
        <li>{I["check"]}{t("Works offline", "অফলাইনে চলে")}</li>
        <li>{I["check"]}{t("Built in Bangladesh", "বাংলাদেশে তৈরি")}</li>
      </ul>
    </div>
    <div class="hero-visual" aria-hidden="true">
      {phone(dshot("01-home", "", "", lazy=False, prio=True), "p1")}
      {phone(bshot("home", "", "", lazy=False), "p2")}
      <div class="chip c1"><img src="{DH["icon"]}" width="34" height="34" alt=""><div><b>{t("Dokan Hisab", "দোকান হিসাব")}</b><span class="s">{t("Live on Google Play", "গুগল প্লে-তে আছে")}</span></div></div>
      <div class="chip c2"><img src="{BM["icon"]}" width="34" height="34" alt=""><div><b>{t("Bornomala", "বর্ণমালা শিখি")}</b><span class="s">{t("Coming soon", "শিগগিরই আসছে")}</span></div></div>
    </div>
  </div>
</section>

<section class="section" id="apps" aria-labelledby="apps-title">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="eyebrow">{t("Apps", "অ্যাপস")}</span>
      <h2 class="h2" id="apps-title">{t("Two apps so far. Each does one job, and does it well.", "এখন পর্যন্ত দুটি অ্যাপ — প্রতিটি একটি কাজ যত্ন নিয়ে করে।")}</h2>
      <p>{t("Open an app to see what it does, screenshots, and what to know before you install.", "কোনো অ্যাপ খুললে দেখবেন সেটি কী করে, স্ক্রিনশট, আর ইনস্টলের আগে কী জানা দরকার।")}</p>
    </div>
    <div class="apps">
      <article class="app-card t-dokan reveal">
        <div class="app-card-body">
          <div class="app-card-top">
            <img class="app-icon" src="{DH["icon"]}" width="64" height="64" alt="" loading="lazy">
            <span class="pill"><span class="dot"></span>{t("Live on Google Play", "গুগল প্লে-তে আছে")}</span>
            <span class="num">01</span>
          </div>
          <h3>{t("Dokan Hisab", "দোকান হিসাব")}</h3>
          <p>{t("A simple notebook for a small shop, on your phone — sales, customer dues, stock and expenses, in Bengali or English.", "ছোট দোকানের সহজ হিসাবের খাতা, ফোনেই — বিক্রি, কাস্টমারের বাকি, স্টক আর খরচ, বাংলা বা ইংরেজিতে।")}</p>
          <ul class="tags">
            <li>{t("Works offline", "অফলাইনে চলে")}</li><li>{t("No account", "অ্যাকাউন্ট লাগে না")}</li><li>{t("PDF reports", "PDF রিপোর্ট")}</li><li>{t("Android 8.0+", "অ্যান্ড্রয়েড ৮.০+")}</li>
          </ul>
          <a class="text-link" href="{DH["url"]}">{t("View Dokan Hisab", "দোকান হিসাব দেখুন")} {I["arrow_r"]}</a>
        </div>
        <div class="app-card-visual" aria-hidden="true">
          {phone(dshot("01-home", "", ""), "sm")}
          {phone(dshot("06-reports", "", ""), "sm")}
        </div>
      </article>

      <article class="app-card t-born reveal">
        <div class="app-card-body">
          <div class="app-card-top">
            <img class="app-icon" src="{BM["icon"]}" width="64" height="64" alt="" loading="lazy">
            <span class="pill"><span class="dot soon"></span>{t("Coming soon to Google Play", "শিগগিরই গুগল প্লে-তে")}</span>
            <span class="num">02</span>
          </div>
          <h3>{t("Bornomala", "বর্ণমালা শিখি")}</h3>
          <p>{t("Bangla, Arabic and numbers for little learners. Each lesson is a short path: listen, look, trace with a finger, then play.", "ছোট্ট শিক্ষার্থীদের জন্য বাংলা, আরবি আর সংখ্যা। প্রতিটি পাঠ একটি ছোট পথ: শোনো, দেখো, আঙুলে লেখো, তারপর খেলো।")}</p>
          <ul class="tags">
            <li>{t("For young children", "ছোটদের জন্য")}</li><li>{t("No ads", "বিজ্ঞাপন নেই")}</li><li>{t("Works offline", "অফলাইনে চলে")}</li><li>{t("Android 8.0+", "অ্যান্ড্রয়েড ৮.০+")}</li>
          </ul>
          <a class="text-link" href="{BM["url"]}">{t("View Bornomala", "বর্ণমালা শিখি দেখুন")} {I["arrow_r"]}</a>
        </div>
        <div class="app-card-visual" aria-hidden="true">
          {phone(bshot("home", "", ""), "sm")}
          {phone(bshot("lesson_see", "", ""), "sm")}
        </div>
      </article>

      <div class="more-card reveal">
        <span class="plus">{I["plus"]}</span>
        <p><b>{t("More apps and web tools are on the way.", "আরও অ্যাপ আর ওয়েব টুল আসছে।")}</b> {t("Each one built the same way: simple, private, and Bengali-first.", "প্রতিটিই একইভাবে তৈরি হবে: সহজ, নিরাপদ, বাংলাকে প্রাধান্য দিয়ে।")}</p>
      </div>
    </div>
  </div>
</section>

<section class="section" id="principles" aria-labelledby="pr-title">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="eyebrow">{t("How I build", "যেভাবে বানাই")}</span>
      <h2 class="h2" id="pr-title">{t("Small, careful software that respects the people using it.", "ছোট, যত্নে তৈরি সফটওয়্যার — যা ব্যবহারকারীকে সম্মান করে।")}</h2>
    </div>
    {principles_block()}
  </div>
</section>

<section class="section" id="work" aria-labelledby="work-title">
  <div class="wrap split">
    <div class="section-head reveal">
      <span class="eyebrow">{t("Work with me", "একসাথে কাজ")}</span>
      <h2 class="h2" id="work-title">{t("Need an app, a website or a small tool?", "অ্যাপ, ওয়েবসাইট বা ছোট কোনো টুল দরকার?")}</h2>
      <p>{t("Besides my own apps, I build for shops, schools and small businesses. Tell me what you have in mind.", "নিজের অ্যাপের পাশাপাশি দোকান, স্কুল আর ছোট ব্যবসার জন্যও কাজ করি। আপনার কী দরকার, জানিয়ে লিখুন।")}</p>
    </div>
    <div class="services reveal">
      <div class="service"><span class="ico">{I["phone"]}</span><div><h3 class="h3">{t("Android apps", "অ্যান্ড্রয়েড অ্যাপ")}</h3><p>{t("Native Android apps that are quick, work offline and speak Bangla.", "দ্রুত, অফলাইনে চলা, বাংলায় কথা বলা নেটিভ অ্যান্ড্রয়েড অ্যাপ।")}</p></div></div>
      <div class="service"><span class="ico">{I["web"]}</span><div><h3 class="h3">{t("Websites", "ওয়েবসাইট")}</h3><p>{t("Clean, fast websites like this one — easy to read on any phone.", "এই সাইটের মতো পরিচ্ছন্ন, দ্রুত ওয়েবসাইট — যেকোনো ফোনে সহজে পড়া যায়।")}</p></div></div>
      <div class="service"><span class="ico">{I["tool"]}</span><div><h3 class="h3">{t("Small digital tools", "ছোট ডিজিটাল টুল")}</h3><p>{t("Calculators, record books and helpers that save a little time every day.", "হিসাব-নিকাশ, খাতা রাখা বা ছোট ছোট কাজের টুল — যা প্রতিদিন একটু করে সময় বাঁচায়।")}</p></div></div>
      <div class="services-foot">
        <p>{t("Write a few lines about your idea.", "আপনার আইডিয়া নিয়ে কয়েক লাইন লিখে পাঠান।")}</p>
        <a class="btn btn-primary" href="{mailto("Project enquiry")}">{t("Start a conversation", "কথা শুরু করুন")} {I["arrow"]}</a>
      </div>
    </div>
  </div>
</section>

{contact_block()}
</main>
'''
home += footer()
write("index.html", home)

# ---------------------------------------------------------------- DOKAN HISAB

dh_ld = {
    "@context": "https://schema.org", "@type": "SoftwareApplication",
    "name": "Dokan Hisab", "alternateName": "দোকান হিসাব",
    "operatingSystem": "Android 8.0 or newer", "applicationCategory": "BusinessApplication",
    "description": "A simple notebook for a small shop: sales, customer dues (khata), stock and expenses, in Bengali or English. Works fully offline; no account needed.",
    "url": SITE + DH["url"], "downloadUrl": PLAY, "installUrl": PLAY,
    "image": SITE + "/assets/img/dokanhisab/icon.webp",
    "screenshot": [SITE + f"/assets/img/dokanhisab/{n}-en.webp" for n in ("01-home", "02-cart", "03-receipt", "05-khata", "06-reports", "08-shops")],
    "inLanguage": ["bn", "en"], "author": ORG, "publisher": ORG,
}

dh = head("Dokan Hisab — a simple shop notebook for Android | Taqwa Tech",
          "দোকান হিসাব — ছোট দোকানের সহজ হিসাবের খাতা | তাকওয়া টেক",
          "Dokan Hisab keeps a small shop's sales, customer dues (khata), stock and expenses on your phone, in Bengali or English. No account, no login, works fully offline. Android 8.0+.",
          DH["url"], "t-dokan", og_image="/assets/img/dokanhisab/icon.webp", jsonld=dh_ld) + header("apps")

dh += f'''<main id="main">
{crumbs("Dokan Hisab", "দোকান হিসাব")}
<section class="p-hero">
  <div class="wrap p-hero-grid">
    <div class="p-hero-copy">
      <div class="p-id">
        <img class="app-icon" src="{DH["icon"]}" width="76" height="76" alt="Dokan Hisab icon" data-alt-en="Dokan Hisab icon" data-alt-bn="দোকান হিসাবের আইকন">
        <div class="meta">
          <span class="p-name">{t("Dokan Hisab", "দোকান হিসাব")}</span>
          <span class="pill"><span class="dot"></span>{t("Live on Google Play", "গুগল প্লে-তে পাওয়া যাচ্ছে")}</span>
        </div>
      </div>
      <h1 class="display">{t('Your shop’s notebook, <span class="grad">on your phone.</span>', 'আপনার দোকানের হিসাবের খাতা, <span class="grad">এখন ফোনেই।</span>')}</h1>
      <p class="lead">{t("Record sales, customer dues (khata), stock and expenses — in Bengali or English. Everything stays on your phone: no account, no login, and no internet needed.",
                         "বিক্রি, কাস্টমারের বাকি (খাতা), স্টক আর খরচ — সব লিখে রাখুন বাংলা বা ইংরেজিতে। সব তথ্য থাকে আপনার ফোনেই: অ্যাকাউন্ট নেই, লগইন নেই, ইন্টারনেটও লাগে না।")}</p>
      <div class="btns">
        <a class="btn btn-accent btn-store" href="{PLAY}" rel="noopener">{PLAY_ICON}<span class="store-text"><small>{t("GET IT ON", "ডাউনলোড করুন")}</small><b>Google Play</b></span></a>
        <a class="btn btn-ghost" href="#features">{t("See features", "ফিচারগুলো দেখুন")} {I["arrow"]}</a>
      </div>
      <p class="note">{t("Requires Android 8.0 or newer.", "অ্যান্ড্রয়েড ৮.০ বা নতুন সংস্করণে চলে।")}</p>
    </div>
    <div class="p-hero-visual">
      {phone(dshot("02-cart", "Dokan Hisab: selling products", "দোকান হিসাব: পণ্য বিক্রি", lazy=False), "side left")}
      {phone(dshot("01-home", "Dokan Hisab home screen with today's sales", "দোকান হিসাবের হোম স্ক্রিন, আজকের বিক্রিসহ", lazy=False, prio=True), "mid")}
      {phone(dshot("05-khata", "Dokan Hisab due book (khata)", "দোকান হিসাবের বাকির খাতা", lazy=False), "side right")}
    </div>
  </div>
</section>

<div class="wrap facts-wrap">
{facts([
    ("Status", "অবস্থা", "Live on Google Play", "গুগল প্লে-তে আছে"),
    ("Platform", "প্ল্যাটফর্ম", "Android 8.0 or newer", "অ্যান্ড্রয়েড ৮.০ বা নতুন"),
    ("Languages", "ভাষা", "Bengali, English", "বাংলা, ইংরেজি"),
    ("Account", "অ্যাকাউন্ট", "Not needed", "লাগে না"),
    ("Internet", "ইন্টারনেট", "Not needed — fully offline", "লাগে না — পুরোপুরি অফলাইন"),
])}
</div>

<section class="section" id="features" aria-labelledby="f-title">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="eyebrow">{t("Features", "ফিচার")}</span>
      <h2 class="h2" id="f-title">{t("Everything a small shop writes down, in one place.", "ছোট দোকানের সব হিসাব, এক জায়গায়।")}</h2>
      <p>{t("Built for the counter: quick to use while a customer is waiting, clear enough to check at the end of the day.", "দোকানের কাউন্টারের কথা ভেবে বানানো: কাস্টমার দাঁড়িয়ে থাকলেও দ্রুত লেখা যায়, দিন শেষে মেলানোও সহজ।")}</p>
    </div>
    {features([
        ("Sell in a few taps", "কয়েক ট্যাপে বিক্রি",
         "Pick products and quantities, add a discount or delivery charge. Take cash, or write the rest as due. Sales can also be entered for an earlier date.",
         "পণ্য আর পরিমাণ বাছুন, চাইলে ছাড় বা ডেলিভারি চার্জ যোগ করুন। নগদ নিন, বাকিটা লিখে রাখুন বাকির খাতায়। আগের তারিখের বিক্রিও তোলা যায়।"),
        ("Receipts", "রসিদ", "Show a receipt on screen, or share it as a text message.", "রসিদ স্ক্রিনে দেখান, অথবা টেক্সট মেসেজ হিসেবে পাঠান।"),
        ("Warranty on the receipt", "রসিদে ওয়ারেন্টি", "Note the warranty period when you sell; it is printed on the receipt.", "বিক্রির সময় ওয়ারেন্টির মেয়াদ লিখে রাখুন — রসিদেও তা ছাপা থাকে।"),
        ("Products & stock", "পণ্য ও স্টক", "Price and unit for each product, a low-stock view, and quick stock top-ups.", "প্রতিটি পণ্যের দাম ও একক, কোন পণ্যের স্টক কম তার তালিকা, আর সহজে নতুন স্টক যোগ।"),
        ("Customers & khata", "কাস্টমার ও বাকির খাতা", "See who owes how much, record payments, and check each customer’s history.", "কার কাছে কত বাকি দেখুন, টাকা পেলে জমা করুন, প্রতিটি কাস্টমারের পুরো হিসাবও দেখুন।"),
        ("Daily expenses", "দৈনিক খরচ", "Note what the shop spends each day, so profit means real profit.", "দোকানের প্রতিদিনের খরচ লিখে রাখুন — যাতে লাভের হিসাব হয় সঠিক।"),
        ("Reports & PDF", "রিপোর্ট ও PDF", "Sales, dues, costs and profit for a day, week, month, year or any date range. Export as PDF.", "এক দিন, সপ্তাহ, মাস, বছর বা যেকোনো সময়ের বিক্রি, বাকি, খরচ আর লাভ। PDF হিসেবে সেভ করুন।"),
        ("Several shops", "একাধিক দোকান", "Run more than one shop in the same app, each with its own products, customers and sales.", "একই অ্যাপে একাধিক দোকান চালান — প্রতিটির আলাদা পণ্য, কাস্টমার আর বিক্রি।"),
        ("Backup & restore", "ব্যাকআপ ও রিস্টোর", "Save everything to a file and restore it later. The app reminds you when there is no recent backup.", "সব তথ্য একটি ফাইলে ব্যাকআপ রাখুন, পরে রিস্টোর করুন। অনেক দিন ব্যাকআপ না নিলে অ্যাপ মনে করিয়ে দেয়।"),
        ("Your language, your currency", "আপনার ভাষা, আপনার মুদ্রা", "Use it in Bengali or English, and change the currency sign to suit you.", "বাংলা বা ইংরেজি — যেটায় সুবিধা। মুদ্রার চিহ্নও নিজের মতো বদলে নিন।"),
    ], wide=(1, 10))}
  </div>
</section>

<section class="section tint" aria-labelledby="shots-title">
  <div class="wrap">
    {gallery("dh", [
        (dshot("01-home", "Home screen", "হোম স্ক্রিন"), "Home", "হোম", "Today’s sales, expenses and dues at a glance.", "আজকের বিক্রি, খরচ আর পাওনা এক নজরে।"),
        (dshot("02-cart", "Selling screen", "বিক্রির স্ক্রিন"), "Sell", "বিক্রি", "Pick products and quantities, then take payment.", "পণ্য আর পরিমাণ বেছে টাকা নিন।"),
        (dshot("03-receipt", "Receipt screen", "রসিদের স্ক্রিন"), "Receipt", "রসিদ", "Show it, or share it as a text message.", "দেখান, অথবা মেসেজে পাঠান।"),
        (dshot("05-khata", "Due book screen", "বাকির খাতার স্ক্রিন"), "Due book", "বাকির খাতা", "Who owes how much, and every payment.", "কার কাছে কত বাকি, কে কবে কত দিল।"),
        (dshot("06-reports", "Reports screen", "রিপোর্টের স্ক্রিন"), "Reports", "রিপোর্ট", "Sales, dues, costs and profit for any period.", "যেকোনো সময়ের বিক্রি, বাকি, খরচ ও লাভ।"),
        (dshot("08-shops", "Shops screen", "দোকানের তালিকা"), "Shops", "দোকান", "Several shops, each kept separately.", "একাধিক দোকান, প্রতিটির হিসাব আলাদা।"),
    ])}
  </div>
</section>

<section class="section" id="good-to-know" aria-labelledby="faq-title">
  <div class="wrap split">
    <div class="section-head reveal">
      <span class="eyebrow">{t("Good to know", "জেনে রাখুন")}</span>
      <h2 class="h2" id="faq-title">{t("Straight answers before you install.", "ইনস্টলের আগে কিছু সোজাসাপ্টা কথা।")}</h2>
      <p>{t("Something else on your mind? Email me.", "আর কিছু জানার থাকলে ইমেইল করুন।")} <a class="text-link" href="mailto:{EMAIL}">{EMAIL}</a></p>
    </div>
    {faq([
        ("Where is my data kept?", "আমার তথ্য কোথায় থাকে?",
         "Only on your phone. There is no account, and the app has no internet permission, so nothing is sent anywhere. If the phone is lost, or the app is uninstalled without a backup, the data cannot be recovered — so make backups regularly.",
         "শুধু আপনার ফোনে। কোনো অ্যাকাউন্ট নেই, আর অ্যাপটির ইন্টারনেট ব্যবহারের অনুমতিই নেই — তাই কোনো তথ্য কোথাও যায় না। ফোন হারালে বা ব্যাকআপ ছাড়া অ্যাপ আনইনস্টল করলে তথ্য আর ফেরত পাওয়া যাবে না — তাই নিয়মিত ব্যাকআপ রাখুন।"),
        ("How do backups work?", "ব্যাকআপ কীভাবে কাজ করে?",
         "The app saves everything to a backup file that you can keep somewhere safe and restore later. It reminds you when there is no recent backup.",
         "অ্যাপটি সব তথ্য একটি ব্যাকআপ ফাইলে সেভ করে — ফাইলটি নিরাপদ কোথাও রেখে পরে রিস্টোর করতে পারবেন। সাম্প্রতিক ব্যাকআপ না থাকলে অ্যাপ মনে করিয়ে দেয়।"),
        ("Is it safe to share reports and backups?", "রিপোর্ট বা ব্যাকআপ শেয়ার করা কি নিরাপদ?",
         "PDF reports and backup files contain customer names, phone numbers and amounts. Share them only with people you trust.",
         "PDF রিপোর্ট ও ব্যাকআপ ফাইলে কাস্টমারের নাম, ফোন নম্বর আর টাকার পরিমাণ থাকে। শুধু বিশ্বস্ত মানুষের সাথেই শেয়ার করুন।"),
        ("Does it take payments or connect to my bank?", "এটা কি টাকা নেয় বা ব্যাংকের সাথে যুক্ত হয়?",
         "No. Dokan Hisab is a record-keeping tool. It does not take payments, and it does not connect to a bank or any online service.",
         "না। দোকান হিসাব শুধু হিসাব লিখে রাখার টুল। এটি কোনো পেমেন্ট নেয় না, ব্যাংক বা কোনো অনলাইন সেবার সাথেও যুক্ত হয় না।"),
        ("Which phones does it run on?", "কোন ফোনে চলবে?",
         "Android phones with Android 8.0 or newer.", "অ্যান্ড্রয়েড ৮.০ বা তার নতুন সংস্করণের যেকোনো অ্যান্ড্রয়েড ফোনে।"),
    ])}
  </div>
</section>

<section class="section" aria-label="More">
  <div class="wrap duo">
    <div class="card reveal">
      <span class="ico">{I["shield"]}</span>
      <h3 class="h3">{t("Privacy", "গোপনীয়তা")}</h3>
      <p>{t("Your records stay on your phone. The full privacy policy explains the details.", "আপনার হিসাব থাকে আপনার ফোনেই। বিস্তারিত আছে পুরো গোপনীয়তা নীতিতে।")}</p>
      <a class="text-link" href="{DOKAN_PRIV}" rel="noopener">{t("Read the privacy policy", "গোপনীয়তা নীতি পড়ুন")} {I["ne"]}</a>
    </div>
    {other_app_card("bm")}
  </div>
</section>
</main>
'''
dh += footer()
write("apps/dokan-hisab/index.html", dh)

# ---------------------------------------------------------------- BORNOMALA

bm_ld = {
    "@context": "https://schema.org", "@type": "SoftwareApplication",
    "name": "Bornomala", "alternateName": "বর্ণমালা শিখি",
    "operatingSystem": "Android 8.0 or newer", "applicationCategory": "EducationalApplication",
    "description": "A children's learning app for Bangla, Arabic and numbers. Short lessons: listen, look, trace, then play. No ads, no account, no internet permission. Coming soon to Google Play.",
    "url": SITE + BM["url"], "image": SITE + "/assets/img/bornomala/home.webp",
    "screenshot": [SITE + f"/assets/img/bornomala/{n}.webp" for n in ("home", "bangla_path", "lesson_see", "lesson_quiz", "math_path", "arabic_path", "rhymes")],
    "inLanguage": ["bn"], "audience": {"@type": "PeopleAudience", "suggestedMaxAge": 8},
    "author": ORG, "publisher": ORG,
}
# no invented age bounds:
del bm_ld["audience"]

bm = head("Bornomala — Bangla, Arabic and numbers for little learners | Taqwa Tech",
          "বর্ণমালা শিখি — ছোটদের বাংলা, আরবি ও সংখ্যা শেখা | তাকওয়া টেক",
          "Bornomala is a children's learning app for Bangla, Arabic and numbers: listen, look, trace with a finger, then play. No ads, no account, no internet. Coming soon to Google Play.",
          BM["url"], "t-born", og_image="/assets/img/bornomala/home.webp", jsonld=bm_ld) + header("apps")

STEPS = [
    ("১", "Listen", "শোনো", "Each lesson is read aloud with the phone’s own text-to-speech voice.", "ফোনের নিজস্ব টেক্সট-টু-স্পিচ কণ্ঠে প্রতিটি পাঠ পড়ে শোনানো হয়।"),
    ("২", "Look", "দেখো", "The letter appears with a picture and a word that begins with it.", "ছবি আর সেই অক্ষর দিয়ে শুরু একটি শব্দের সাথে অক্ষরটি দেখা যায়।"),
    ("৩", "Trace", "লেখো", "Trace the letter with a finger — it only counts when the whole letter is filled.", "আঙুল দিয়ে অক্ষরটি লেখো — পুরো অক্ষর ভরাট হলে তবেই হবে।"),
    ("৪", "Play", "খেলো", "A short game to finish, and stars that reward the effort.", "শেষে ছোট একটা খেলা, আর চেষ্টার পুরস্কার হিসেবে তারা।"),
]
steps_html = '<div class="principles">' + "".join(
    f'<div class="principle reveal"><div class="ico"><span class="glyph">{n}</span></div><h3 class="h3">{t(a, b)}</h3><p>{t(c, d)}</p></div>'
    for n, a, b, c, d in STEPS) + "</div>"

bm += f'''<main id="main">
{crumbs("Bornomala", "বর্ণমালা শিখি")}
<section class="p-hero">
  <div class="wrap p-hero-grid">
    <div class="p-hero-copy">
      <div class="p-id">
        <img class="app-icon" src="{BM["icon"]}" width="76" height="76" alt="Bornomala icon" data-alt-en="Bornomala icon" data-alt-bn="বর্ণমালা শিখির আইকন">
        <div class="meta">
          <span class="p-name">{t("Bornomala", "বর্ণমালা শিখি")}</span>
          <span class="pill"><span class="dot soon"></span>{t("Coming soon to Google Play", "শিগগিরই গুগল প্লে-তে")}</span>
        </div>
      </div>
      <h1 class="display">{t('Listen, look, trace, play — <span class="grad">first letters, gently.</span>', 'শোনো, দেখো, লেখো, খেলো — <span class="grad">আনন্দে প্রথম অক্ষর শেখা।</span>')}</h1>
      <p class="lead">{t("Bangla, Arabic and numbers for little learners. Each lesson is a short path, and stars reward effort. No ads, no account, no internet.",
                         "ছোট্ট শিক্ষার্থীদের জন্য বাংলা, আরবি আর সংখ্যা। প্রতিটি পাঠ একটি ছোট পথ, আর চেষ্টার জন্য মেলে তারা। কোনো বিজ্ঞাপন নেই, অ্যাকাউন্ট নেই, ইন্টারনেটও লাগে না।")}</p>
      <div class="btns">
        <a class="btn btn-accent" href="{mailto("Bornomala launch")}">{I["mail"]} {t("Tell me when it launches", "প্রকাশ হলে আমাকে জানান")}</a>
        <a class="btn btn-ghost" href="#paths">{t("See what’s inside", "ভেতরে কী আছে দেখুন")} {I["arrow"]}</a>
      </div>
      <p class="note">{t("Not on Google Play yet. Will run on Android 8.0 or newer.", "এখনো গুগল প্লে-তে আসেনি। অ্যান্ড্রয়েড ৮.০ বা নতুন সংস্করণে চলবে।")}</p>
    </div>
    <div class="p-hero-visual">
      {phone(bshot("bangla_path", "Bornomala: the Bangla learning path", "বর্ণমালা শিখি: বাংলা শেখার পথ", lazy=False), "side left")}
      {phone(bshot("home", "Bornomala home screen", "বর্ণমালা শিখির হোম স্ক্রিন", lazy=False), "mid")}
      {phone(bshot("lesson_see", "A lesson: look at the letter with a picture", "পাঠ: ছবির সাথে অক্ষর দেখা", lazy=False), "side right")}
    </div>
  </div>
</section>

<div class="wrap facts-wrap">
{facts([
    ("Status", "অবস্থা", "Coming soon", "শিগগিরই আসছে"),
    ("Made for", "যাদের জন্য", "Young children", "ছোট শিশুরা"),
    ("Subjects", "বিষয়", "Bangla, Arabic, maths", "বাংলা, আরবি, গণিত"),
    ("Ads", "বিজ্ঞাপন", "None", "নেই"),
    ("Internet", "ইন্টারনেট", "Not needed", "লাগে না"),
])}
</div>

<section class="section" id="how" aria-labelledby="how-title">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="eyebrow">{t("How a lesson works", "পাঠ যেভাবে চলে")}</span>
      <h2 class="h2" id="how-title">{t("Four short steps, the way children actually learn.", "চারটি ছোট ধাপ — শিশুরা যেভাবে স্বাভাবিকভাবে শেখে।")}</h2>
    </div>
    {steps_html}
  </div>
</section>

<section class="section" id="paths" aria-labelledby="paths-title">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="eyebrow">{t("Learning paths", "শেখার পথ")}</span>
      <h2 class="h2" id="paths-title">{t("From the first letter to whole words.", "প্রথম অক্ষর থেকে পুরো শব্দ পর্যন্ত।")}</h2>
    </div>
    {features([
        ("Bangla", "বাংলা", "Vowels, consonants, kar signs, phola and conjunct letters — then reading words syllable by syllable.", "স্বরবর্ণ, ব্যঞ্জনবর্ণ, কার, ফলা আর যুক্তবর্ণ — তারপর ভেঙে ভেঙে শব্দ পড়া।"),
        ("Maths", "গণিত", "Numbers 1–100, counting, addition, subtraction, shapes and English numerals.", "১ থেকে ১০০ পর্যন্ত সংখ্যা, গোনা, যোগ, বিয়োগ, আকৃতি আর ইংরেজি সংখ্যা।"),
        ("Arabic", "আরবি", "Letters, harakat, tanween and jazm, then joining letters to read words.", "হরফ, হরকত, তানভীন ও জযম — তারপর হরফ জুড়ে শব্দ পড়া।"),
        ("Rhymes & duas", "ছড়া ও দোয়া", "Read line by line, with the current line highlighted.", "লাইন ধরে ধরে পড়া — যে লাইন পড়া হচ্ছে, সেটি আলাদা করে দেখানো হয়।"),
        ("Tracing that checks", "মনোযোগ দিয়ে লেখা", "A letter only counts as written when the whole shape is filled in.", "পুরো অক্ষরটি ভরাট হলে তবেই লেখা সম্পূর্ণ হয়।"),
        ("A parent area", "অভিভাবকের অংশ", "Parent options, like resetting progress, sit behind a simple sum.", "অগ্রগতি রিসেটের মতো অভিভাবকের অপশনগুলো খুলতে একটি সহজ অঙ্কের উত্তর দিতে হয়।"),
    ])}
  </div>
</section>

<section class="section tint" aria-labelledby="shots-title">
  <div class="wrap">
    {gallery("bm", [
        (bshot("home", "Home screen", "হোম স্ক্রিন"), "Home", "হোম", "Choose what to learn today.", "আজ কী শিখবে, বেছে নাও।"),
        (bshot("bangla_path", "Bangla path", "বাংলার পথ"), "Bangla path", "বাংলার পথ", "One letter after another, in short lessons.", "একটির পর একটি অক্ষর, ছোট ছোট পাঠে।"),
        (bshot("lesson_see", "Look step of a lesson", "পাঠের ‘দেখো’ ধাপ"), "Look", "দেখো", "A picture and a word for each letter.", "প্রতিটি অক্ষরের সাথে ছবি আর শব্দ।"),
        (bshot("lesson_quiz", "Play step of a lesson", "পাঠের ‘খেলো’ ধাপ"), "Play", "খেলো", "Hear the letter, tap the right one.", "শুনে সঠিক বর্ণে চাপ দাও।"),
        (bshot("math_path", "Maths path", "গণিতের পথ"), "Maths path", "গণিতের পথ", "Counting, sums and shapes.", "গোনা, যোগ-বিয়োগ আর আকৃতি।"),
        (bshot("arabic_path", "Arabic path", "আরবির পথ"), "Arabic path", "আরবির পথ", "Letters, harakat and joining.", "হরফ, হরকত আর হরফ জোড়া।"),
        (bshot("rhymes", "Rhymes and duas", "ছড়া ও দোয়া"), "Rhymes & duas", "ছড়া ও দোয়া", "The line being read is highlighted.", "যে লাইন পড়া হচ্ছে, সেটি আলাদা করে দেখায়।"),
    ])}
  </div>
</section>

<section class="section" id="good-to-know" aria-labelledby="faq-title">
  <div class="wrap split">
    <div class="section-head reveal">
      <span class="eyebrow">{t("For parents", "অভিভাবকদের জন্য")}</span>
      <h2 class="h2" id="faq-title">{t("Good to know before you hand over the phone.", "সন্তানের হাতে ফোন দেওয়ার আগে জেনে রাখুন।")}</h2>
      <p>{t("Questions? Email me.", "কোনো প্রশ্ন থাকলে ইমেইল করুন।")} <a class="text-link" href="mailto:{EMAIL}">{EMAIL}</a></p>
    </div>
    {faq([
        ("Is it safe for my child?", "আমার সন্তানের জন্য কি নিরাপদ?",
         "There are no ads, no in-app purchases, no account and no links that lead out of the app. It has no internet permission and uses no advertising or analytics software from other companies.",
         "কোনো বিজ্ঞাপন নেই, অ্যাপের ভেতরে কেনাকাটা নেই, অ্যাকাউন্ট নেই, আর অ্যাপের বাইরে নিয়ে যায় এমন কোনো লিংকও নেই। অ্যাপটির ইন্টারনেট ব্যবহারের অনুমতি নেই, অন্য কোম্পানির কোনো বিজ্ঞাপন বা অ্যানালিটিক্স সফটওয়্যারও নেই।"),
        ("What does it store?", "অ্যাপটি কী কী সংরক্ষণ করে?",
         "Only progress, and only on the phone: finished lessons, stars, and lessons done today. Uninstalling the app, or choosing Reset progress in the parent area, removes it.",
         "শুধু অগ্রগতি, তাও কেবল ফোনেই: কোন পাঠ শেষ হয়েছে, কতগুলো তারা, আর আজ কয়টি পাঠ হলো। অ্যাপ আনইনস্টল করলে, বা অভিভাবকের অংশ থেকে অগ্রগতি রিসেট করলে এগুলো মুছে যায়।"),
        ("Where does the voice come from?", "কণ্ঠটা কোথা থেকে আসে?",
         "Lessons are read aloud by your phone’s own text-to-speech voice, on the device. The app does not record anything.",
         "পাঠগুলো ফোনের নিজস্ব টেক্সট-টু-স্পিচ কণ্ঠে, ফোনের ভেতরেই পড়ে শোনানো হয়। অ্যাপটি কিছুই রেকর্ড করে না।"),
        ("When will it be available?", "কবে পাওয়া যাবে?",
         "It is coming to Google Play soon. Email me and I will let you know when it is out.",
         "শিগগিরই গুগল প্লে-তে আসছে। ইমেইল করুন — প্রকাশ হলেই জানিয়ে দেব।"),
        ("Which phones will it run on?", "কোন ফোনে চলবে?",
         "Android phones with Android 8.0 or newer.", "অ্যান্ড্রয়েড ৮.০ বা তার নতুন সংস্করণের যেকোনো অ্যান্ড্রয়েড ফোনে।"),
    ])}
  </div>
</section>

<section class="section" aria-label="More">
  <div class="wrap duo">
    <a class="card reveal" href="/bornomala/privacy/">
      <span class="ico">{I["shield"]}</span>
      <h3 class="h3">{t("Privacy", "গোপনীয়তা")}</h3>
      <p>{t("Bornomala collects nothing. Read the short, plain privacy policy.", "বর্ণমালা শিখি কোনো তথ্য সংগ্রহ করে না। ছোট ও সহজ ভাষায় লেখা গোপনীয়তা নীতিটি পড়ুন।")}</p>
      <span class="text-link">{t("Read the privacy policy", "গোপনীয়তা নীতি পড়ুন")} {I["arrow_r"]}</span>
    </a>
    {other_app_card("dh")}
  </div>
</section>
</main>
'''
bm += footer()
write("apps/bornomala/index.html", bm)

# ---------------------------------------------------------------- ABOUT

about = head("About — Md Ibrahim Howlader, Taqwa Tech Online Center",
             "পরিচিতি — মো. ইব্রাহিম হাওলাদার, তাকওয়া টেক অনলাইন সেন্টার",
             "Md Ibrahim Howlader is an independent Android developer in Shariatpur, Bangladesh. Through Taqwa Tech Online Center he designs, writes and publishes simple, Bengali-first apps.",
             "/about/", jsonld={"@context": "https://schema.org", "@type": "AboutPage", "url": SITE + "/about/",
                                 "mainEntity": {"@type": "Person", "name": "Md Ibrahim Howlader", "alternateName": "মো. ইব্রাহিম হাওলাদার",
                                                "jobTitle": "Founder & Android developer", "worksFor": ORG}}) + header("about")

about += f'''<main id="main">
<section class="about-hero">
  <div class="wrap" style="display:grid;gap:22px;justify-items:start">
    <span class="eyebrow">{t("About", "পরিচিতি")}</span>
    <h1 class="display">{t('Hi, I’m Ibrahim. <span class="grad">I build apps for everyday Bangladesh.</span>', 'হ্যালো, আমি ইব্রাহিম। <span class="grad">প্রতিদিনের বাংলাদেশের জন্য অ্যাপ বানাই।</span>')}</h1>
    <p class="lead">{t("An independent Android developer from Shariatpur, building simple, Bengali-first apps under the name Taqwa Tech Online Center.", "শরীয়তপুরের একজন স্বাধীন অ্যান্ড্রয়েড ডেভেলপার। তাকওয়া টেক অনলাইন সেন্টার নামে সহজ, বাংলাভিত্তিক অ্যাপ বানাই।")}</p>
  </div>
</section>

<section class="section" style="padding-top:clamp(24px,4vw,48px)" aria-label="Story">
  <div class="wrap about-grid">
    <div class="prose reveal">
      <p>{t("My name is <strong>Md Ibrahim Howlader</strong>. Taqwa Tech Online Center is my studio, and I design, write and publish every app myself — from the first sketch to the Play Store listing.",
             "আমার নাম <strong>মো. ইব্রাহিম হাওলাদার</strong>। তাকওয়া টেক অনলাইন সেন্টার আমার স্টুডিও — প্রথম খসড়া থেকে প্লে স্টোরে প্রকাশ পর্যন্ত প্রতিটি অ্যাপ আমি নিজেই ডিজাইন করি, কোড লিখি এবং প্রকাশ করি।")}</p>
      <p>{t("I build for everyday needs close to home: a shopkeeper keeping track of sales and dues, a child learning the first letters. The apps are Bengali-first, they keep data on the phone, and they don’t need the internet.",
             "আমি বানাই চেনা, প্রতিদিনের প্রয়োজনের জন্য — দোকানদারের বিক্রি আর বাকির হিসাব, কিংবা শিশুর প্রথম অক্ষর শেখা। অ্যাপগুলো বাংলাকে প্রাধান্য দেয়, তথ্য রাখে ফোনেই, আর চলে ইন্টারনেট ছাড়াই।")}</p>
      <p>{t("<strong>Dokan Hisab</strong> is live on Google Play, and <strong>Bornomala</strong> is coming soon. More apps and web tools are on the way — and I also build apps, websites and small tools for others.",
             "<strong>দোকান হিসাব</strong> এখন গুগল প্লে-তে পাওয়া যাচ্ছে, আর <strong>বর্ণমালা শিখি</strong> আসছে শিগগিরই। আরও অ্যাপ ও ওয়েব টুলের কাজ চলছে — পাশাপাশি অন্যদের জন্যও অ্যাপ, ওয়েবসাইট আর ছোট টুল বানাই।")}</p>
      <div class="btns" style="margin-top:8px">
        <a class="btn btn-primary" href="/#apps">{t("See the apps", "অ্যাপগুলো দেখুন")} {I["arrow"]}</a>
        <a class="btn btn-ghost" href="mailto:{EMAIL}">{I["mail"]} {t("Email me", "ইমেইল করুন")}</a>
      </div>
    </div>
    <aside class="idcard reveal" aria-label="Studio details">
      <div class="idcard-top">
        <img src="/assets/logo.svg" width="52" height="52" alt="">
        <div><b>{t("Taqwa Tech Online Center", "তাকওয়া টেক অনলাইন সেন্টার")}</b><span>{t("Independent app studio", "স্বাধীন অ্যাপ স্টুডিও")}</span></div>
      </div>
      <dl>
        <div><dt>{t("Founder", "প্রতিষ্ঠাতা")}</dt><dd>{t("Md Ibrahim Howlader", "মো. ইব্রাহিম হাওলাদার")}</dd></div>
        <div><dt>{t("Role", "ভূমিকা")}</dt><dd>{t("Designer & developer", "ডিজাইনার ও ডেভেলপার")}</dd></div>
        <div><dt>{t("Based in", "অবস্থান")}</dt><dd>{t("Shariatpur, Bangladesh", "শরীয়তপুর, বাংলাদেশ")}</dd></div>
        <div><dt>{t("Focus", "কাজের ক্ষেত্র")}</dt><dd>{t("Bengali-first Android apps", "বাংলাভিত্তিক অ্যান্ড্রয়েড অ্যাপ")}</dd></div>
        <div><dt>{t("Apps", "অ্যাপস")}</dt><dd><a href="{DH["url"]}">{t("Dokan Hisab", "দোকান হিসাব")}</a>, <a href="{BM["url"]}">{t("Bornomala", "বর্ণমালা শিখি")}</a></dd></div>
        <div><dt>{t("Email", "ইমেইল")}</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
      </dl>
    </aside>
  </div>
</section>

<section class="section" aria-labelledby="pr-title">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="eyebrow">{t("Principles", "নীতি")}</span>
      <h2 class="h2" id="pr-title">{t("What every app I make has in common.", "আমার প্রতিটি অ্যাপে যা একই রকম।")}</h2>
    </div>
    {principles_block()}
  </div>
</section>

<section class="section" aria-labelledby="apps-title">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="eyebrow">{t("Apps", "অ্যাপস")}</span>
      <h2 class="h2" id="apps-title">{t("What I’ve made so far.", "এখন পর্যন্ত যা বানিয়েছি।")}</h2>
    </div>
    <div class="duo">{other_app_card("dh")}{other_app_card("bm")}</div>
  </div>
</section>

{contact_block()}
</main>
'''
about += footer()
write("about/index.html", about)

# ---------------------------------------------------------------- PRIVACY (Bornomala)

def sec(h_en, h_bn, body):
    return f'<h2>{t(h_en, h_bn)}</h2>{body}'


def para(en, bn):
    return f'<p>{t(en, bn)}</p>'


priv = head("Bornomala — Privacy policy | Taqwa Tech",
            "বর্ণমালা শিখি — গোপনীয়তা নীতি | তাকওয়া টেক",
            "Privacy policy for Bornomala (বর্ণমালা শিখি), a children's learning app by Taqwa Tech Online Center. The app collects no personal information, has no ads and no internet permission.",
            "/bornomala/privacy/", "t-born") + header("apps")

priv += f'''<main id="main">
{crumbs("Privacy policy", "গোপনীয়তা নীতি", ("/apps/bornomala/", "Bornomala", "বর্ণমালা শিখি"))}
<div class="wrap">
  <article class="legal">
    <header class="legal-head">
      <span class="pill"><img src="{BM["icon"]}" width="20" height="20" alt="" style="border-radius:6px">{t("Bornomala", "বর্ণমালা শিখি")}</span>
      <h1 class="display" style="font-size:clamp(2.2rem,5vw,3.4rem)">{t("Privacy policy", "গোপনীয়তা নীতি")}</h1>
      <p class="muted" style="margin:0">{t("Last updated: 21 December 2026", "সর্বশেষ হালনাগাদ: ২১ ডিসেম্বর ২০২৬")}</p>
    </header>
    <div class="legal-sum">
      <div><b>{t("Nothing collected", "কিছুই সংগ্রহ করা হয় না")}</b><span>{t("No personal information, no sign-up.", "কোনো ব্যক্তিগত তথ্য নয়, সাইন-আপও নয়।")}</span></div>
      <div><b>{t("No internet", "ইন্টারনেট নেই")}</b><span>{t("Nothing leaves the phone.", "কোনো তথ্য ফোনের বাইরে যায় না।")}</span></div>
      <div><b>{t("No ads", "বিজ্ঞাপন নেই")}</b><span>{t("No advertising or analytics software.", "বিজ্ঞাপন বা অ্যানালিটিক্স সফটওয়্যার নেই।")}</span></div>
    </div>
    <div class="legal-body">
      {para("Bornomala (বর্ণমালা শিখি) is a learning app for young children, made by Taqwa Tech Online Center. This page explains, in plain words, what the app does and does not do with information.",
            "বর্ণমালা শিখি ছোট শিশুদের জন্য একটি শেখার অ্যাপ, তৈরি করেছে তাকওয়া টেক অনলাইন সেন্টার। অ্যাপটি তথ্য নিয়ে কী করে আর কী করে না, সহজ ভাষায় তা এই পাতায় লেখা আছে।")}
      {sec("Information we collect", "আমরা কী তথ্য সংগ্রহ করি", para(
          "None. The app does not collect any personal information — no name, email address, phone number, age, photo or location. There is no sign-up and no login.",
          "কোনোটিই না। অ্যাপটি কোনো ব্যক্তিগত তথ্য সংগ্রহ করে না — নাম, ইমেইল, ফোন নম্বর, বয়স, ছবি বা অবস্থান, কিছুই না। কোনো সাইন-আপ বা লগইনও নেই।"))}
      {sec("Ads and other companies", "বিজ্ঞাপন ও অন্য কোম্পানি", para(
          "There are no ads, and the app contains no advertising or analytics software from other companies.",
          "অ্যাপে কোনো বিজ্ঞাপন নেই, এবং অন্য কোনো কোম্পানির বিজ্ঞাপন বা অ্যানালিটিক্স সফটওয়্যারও নেই।"))}
      {sec("Internet and permissions", "ইন্টারনেট ও অনুমতি", para(
          "The app does not have internet permission, so nothing can leave the phone. It does not access contacts, the camera, the microphone, storage or location.",
          "অ্যাপটির ইন্টারনেট ব্যবহারের অনুমতি নেই, তাই কোনো তথ্য ফোনের বাইরে যেতে পারে না। অ্যাপটি কন্টাক্ট, ক্যামেরা, মাইক্রোফোন, স্টোরেজ বা অবস্থান — কিছুই ব্যবহার করে না।"))}
      {sec("Purchases and links", "কেনাকাটা ও লিংক", para(
          "There are no in-app purchases, and no links that lead a child out of the app.",
          "অ্যাপের ভেতরে কোনো কেনাকাটা নেই, আর শিশুকে অ্যাপের বাইরে নিয়ে যায় এমন কোনো লিংকও নেই।"))}
      {sec("What is stored on the phone", "ফোনে কী সংরক্ষিত থাকে", para(
          "Only the child’s progress, and only on the phone:", "শুধু শিশুর অগ্রগতি, তাও কেবল ফোনেই:") +
          f'<ul><li>{t("finished lessons", "কোন কোন পাঠ শেষ হয়েছে")}</li><li>{t("stars earned", "কতগুলো তারা পাওয়া গেছে")}</li><li>{t("lessons done today", "আজ কয়টি পাঠ হয়েছে")}</li></ul>' +
          para("This is removed when the app is uninstalled, or when a parent chooses Reset progress in the parent area.",
               "অ্যাপ আনইনস্টল করলে, অথবা অভিভাবকের অংশ থেকে ‘অগ্রগতি রিসেট’ বেছে নিলে এগুলো মুছে যায়।"))}
      {sec("Voice", "কণ্ঠ", para(
          "Lessons are spoken using the phone’s own text-to-speech voice or voice files included in the app. Speech happens on the device, and the app records nothing.",
          "পাঠগুলো শোনানো হয় ফোনের নিজস্ব টেক্সট-টু-স্পিচ কণ্ঠে, অথবা অ্যাপের ভেতরে থাকা অডিও ফাইল দিয়ে। সবকিছু ফোনের ভেতরেই হয়, আর অ্যাপটি কিছুই রেকর্ড করে না।"))}
      {sec("Children", "শিশুরা", para(
          "Bornomala is made for young children, and nothing is collected from them. The parent area is protected by a simple sum.",
          "বর্ণমালা শিখি ছোট শিশুদের জন্য তৈরি, এবং তাদের কাছ থেকে কোনো তথ্য নেওয়া হয় না। অভিভাবকের অংশটি একটি সহজ অঙ্ক দিয়ে সুরক্ষিত।"))}
      {sec("Changes", "পরিবর্তন", para(
          "If anything about this ever changes, this page will be updated first.",
          "এ বিষয়ে কখনো কিছু বদলালে, সবার আগে এই পাতাটি হালনাগাদ করা হবে।"))}
      {sec("Contact", "যোগাযোগ", f'<p>{t("Taqwa Tech Online Center, Shariatpur, Bangladesh", "তাকওয়া টেক অনলাইন সেন্টার, শরীয়তপুর, বাংলাদেশ")}<br>{t("Email", "ইমেইল")}: <a href="mailto:{EMAIL}">{EMAIL}</a></p>')}
    </div>
  </article>
</div>
</main>
'''
priv += footer()
write("bornomala/privacy/index.html", priv)

# ---------------------------------------------------------------- 404

nf = head("Page not found | Taqwa Tech", "পাতাটি পাওয়া যায়নি | তাকওয়া টেক",
          "This page could not be found.", "/404.html", noindex=True) + header()
nf += f'''<main id="main">
<section class="nf">
  <div class="wrap inner">
    <span class="code">404</span>
    <h1 class="h2">{t("This page doesn’t exist.", "এই পাতাটি খুঁজে পাওয়া যায়নি।")}</h1>
    <p class="muted" style="margin:0">{t("It may have moved. Try one of these instead.", "হয়তো সরানো হয়েছে। নিচের কোনোটি দেখুন।")}</p>
    <div class="btns">
      <a class="btn btn-primary" href="/">{t("Go home", "হোমে যান")} {I["arrow"]}</a>
      <a class="btn btn-ghost" href="{DH["url"]}">{t("Dokan Hisab", "দোকান হিসাব")}</a>
      <a class="btn btn-ghost" href="{BM["url"]}">{t("Bornomala", "বর্ণমালা শিখি")}</a>
    </div>
  </div>
</section>
</main>
'''
nf += footer()
write("404.html", nf)

# ---------------------------------------------------------------- robots / sitemap
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
urls = ["/", "/apps/dokan-hisab/", "/apps/bornomala/", "/about/", "/bornomala/privacy/"]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in urls:
    sm += f"  <url><loc>{SITE}{u}</loc><lastmod>2026-12-21</lastmod></url>\n"
sm += "</urlset>\n"
write("sitemap.xml", sm)
print("ok")
