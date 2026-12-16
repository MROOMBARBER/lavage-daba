"""Build the static commercial pages. Run python3 -B _site_src/build.py from the repo."""
from html import escape
import json
from pathlib import Path
from urllib.parse import quote

from content import (AREA, CITY, INTERIOR, OTHERS, PACKS, PAGES, PHONE, QUESTIONS,
                     SITE, VEHICLES, VIP, ZONES, zone_url)
from icons import icon, sprite

ROOT = Path(__file__).resolve().parent.parent
IMG = "/assets/img/"
AREAS = {zone_url(k): v for k, v in ZONES.items()}


def page_head(path, faq):
    title, description = PAGES[path]
    url = SITE + path
    zone = AREAS.get(path, ("Casablanca",))[0]
    image = SITE + IMG + "partage.jpg"
    business = {"@id": SITE + "/#business"}
    catalog = {"@type": "OfferCatalog", "name": "Formules de lavage",
               "itemListElement": [
                   {"@type": "Offer", "name": p['name'], "price": p['price'], "priceCurrency": "MAD",
                    "url": url + "#" + p["slug"], "itemOffered": {"@type": "Service", "name": "Lavage " + p["name"],
                    "description": ". ".join(p["features"])}} for p in PACKS]}
    graph = [
        {"@type": "AutoWash", **business, "name": "Lavage Daba", "alternateName": ["LavageDaba.com", "Wash Daba"],
         "url": SITE + "/", "telephone": "+" + PHONE, "image": image, "logo": SITE + "/assets/signature.svg",
         "priceRange": "100-800 MAD", "currenciesAccepted": "MAD", "paymentAccepted": "Cash",
         "areaServed": {"@type": "City", "name": "Casablanca"},
         "address": {"@type": "PostalAddress", "addressLocality": "Casablanca", "addressCountry": "MA"},
         "openingHours": "Mo-Su 08:00-20:00", "hasOfferCatalog": catalog},
        {"@type": "WebSite", "@id": SITE + "/#website", "name": "Lavage Daba", "url": SITE + "/",
         "inLanguage": "fr-MA", "publisher": business},
        {"@type": "Service", "@id": url + "#service", "name": title.split(" | ")[0], "url": url,
         "provider": business, "areaServed": zone, "description": description},
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "description": description,
         "name": title, "inLanguage": "fr-MA", "about": {"@id": url + "#service"},
         "isPartOf": {"@id": SITE + "/#website"}},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
    ]
    schema = json.dumps({"@context": "https://schema.org", "@graph": graph},
                        ensure_ascii=False, separators=(",", ":"))
    return f"""<!doctype html>
<html lang="fr-MA">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(description)}">
  <meta name="robots" content="index,follow,max-image-preview:large">
  <link rel="canonical" href="{url}">
  <meta name="theme-color" content="#060e13">
  <link rel="icon" type="image/svg+xml" href="/assets/signature.svg">
  <link rel="preload" href="/assets/img/lavage-mobile.avif" media="(max-width: 760px)" type="image/avif" as="image" fetchpriority="high">
  <link rel="preload" href="/assets/fonts/dm-700.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/assets/site.css">
  <script defer src="/assets/site.js"></script>
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Lavage Daba">
  <meta property="og:locale" content="fr_MA">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(description)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{image}">
  <meta property="og:image:alt" content="Lavage à la mousse sur une voiture turquoise">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{escape(title)}">
  <meta name="twitter:description" content="{escape(description)}">
  <meta name="twitter:image" content="{image}">
  <script type="application/ld+json">{schema}</script>
</head>"""


def brand():
    return """<a class="brand" href="/" aria-label="LavageDaba, accueil">
      <img width="40" height="42" src="/assets/signature.svg" alt="">
      <span>Lavage<span>Daba</span></span></a>"""


def phone(where, label="06 61 38 91 43"):
    return f'<a href="tel:+{PHONE}" class="phone" data-cta="{where}" aria-label="Appeler le 06 61 38 91 43">{icon("phone")}<span>{label}</span></a>'


def whatsapp(path, where, text, pack=None, style="primary"):
    zone = AREAS.get(path, ("Casablanca",))[0]
    if path == VIP and pack is None:
        pack = PACKS[2]
    service = f"le lavage {pack['name']} à {pack['price']} DH" if pack else "un lavage auto"
    if not pack and path == INTERIOR:
        service += " avec nettoyage intérieur"
    msg = f"Bonjour Lavage Daba, je souhaite réserver {service} à domicile à {zone}. "
    if zone == 'Bouskoura':
        msg += "Pouvez-vous confirmer le déplacement et le prix total ? "
    msg += "Quels sont vos prochains créneaux ?"
    name = pack['name'] if pack else ''
    label = f'aria-label="Réserver {name} sur WhatsApp"' if name else 'aria-label="Réserver sur WhatsApp"'
    return f'<a class="button {style}" {label} data-cta="{where}" data-pack="{name}" href="https://wa.me/{PHONE}?text={quote(msg)}" target="_blank" rel="noopener noreferrer">{icon("wa")}{text}</a>'


def header(path):
    home = "#accueil" if path == "/" else "/"
    active = 'aria-current="page"' if path == "/" else ""
    return f"""<header class="header">
  <div class="wrap bar">
    {brand()}
    <nav aria-label="Principal" id="nav">
      <a href="{home}" {active}>Accueil</a>
      <a href="#packs">Nos formules</a>
      <a href="#reservation">Comment ça marche</a>
      <a href="#zones">Zones</a>
      <a href="#faq">FAQ</a>
    </nav>
    {phone("header")}
    <button class="menu" aria-expanded="false" aria-controls="nav" aria-label="Menu" hidden>{icon('menu')}{icon('close')}</button>
  </div>
</header>"""


def photo(name):
    return f"""<picture class="shot {name}">
    <source media="(max-width: 760px)" type="image/avif" srcset="{IMG}{name}-mobile.avif">
    <source media="(max-width: 760px)" srcset="{IMG}{name}-mobile.webp">
    <source type="image/avif" srcset="{IMG}{name}.avif">
    <img width="1920" height="819" fetchpriority="high" alt="" src="{IMG}{name}.webp">
  </picture>"""


def hero(path):
    zone = AREAS.get(path, ("Casablanca",))[0]
    if path in AREAS:
        heading = f"Lavage auto <span>à {zone}.</span>"
    else:
        heading = {
            "/": 'Lavage auto <span>à domicile<span aria-hidden="true">.</span></span><span class="sr"> à Casablanca</span>',
            CITY: 'Lavage auto <span>à Casablanca.</span>',
            AREA: 'Nos zones <span>à Casablanca.</span>',
            VIP: 'Lavage auto <span>VIP Complet.</span>',
            INTERIOR: 'Nettoyage <span>intérieur.</span>',
        }[path]
    lead = 'Intérieur et extérieur, chez vous ou au bureau.<br>Dès <strong>100 DH</strong>, déplacement inclus.'
    if path == INTERIOR:
        lead = 'De l’aspiration au soin des sièges.<br>Intérieur et extérieur dès <strong>100 DH</strong>.'
    if path == VIP:
        lead = 'Sièges, moquettes, cuir et carrosserie.<br>Le soin complet à domicile pour <strong>800 DH</strong>.'
    if path == AREA:
        lead = 'Repérez votre quartier et vérifiez l’accès au parking.<br>Lavage à domicile dès <strong>100 DH</strong>.'
    if path in AREAS:
        lead = 'Lavage intérieur et extérieur à domicile.<br>Dès <strong>100 DH</strong>, sur rendez-vous.'
    if zone == "Bouskoura":
        lead = 'Lavage à domicile dès <strong>100 DH</strong>.<br>Déplacement et tarif total à confirmer.'
    secondary = ("#zones", "Voir les quartiers", "Quartiers") if path == AREA else ("#packs", "Voir les tarifs", "Nos tarifs")
    location = "Bouskoura" if zone == "Bouskoura" else "Casablanca"
    return f"""<section class="hero" aria-labelledby="main-title">
  <div class="scene" aria-hidden="true">
    {photo('lavage')}
    <template id="after">{photo('brillance')}</template>
  </div>
  <div class="wrap stage">
    <div class="intro">
      <p class="place">{icon('pin')}{location}</p>
      <h1 id="main-title">{heading}</h1>
      <p class="lead">{lead}</p>
      <div class="actions">
        {whatsapp(path,"hero","Réserver sur WhatsApp")}
        <a class="button secondary" href="{secondary[0]}"><span class="wide">{secondary[1]}</span><span class="compact">{secondary[2]}</span>{icon('down')}</a>
      </div>
      <div class="assurances">
        <span>{icon('clock')}7j/7 · 8h – 20h</span>
        <span>{icon('shield')}Paiement sur place</span>
      </div>
    </div>
    <div class="switcher" role="group" aria-label="Aperçu illustratif du lavage" hidden>
      <button type="button" aria-pressed="true">{icon('drop')}Lavage</button>
      <button type="button" aria-pressed="false">{icon('shine')}Résultat</button>
    </div>
    <span class="sr" id="image-status" role="status"></span>
  </div>
</section>"""


def packs(path):
    markup = []
    for n, p in enumerate(PACKS):
        badge = f'<span class="badge">{icon("star")} Le plus choisi</span>' if n == 1 else ''
        items = ''.join(f'<li>{icon("check")}{x}</li>' for x in p["features"])
        markup.append(f"""<article id="{p["slug"]}" class="pack {'featured' if n==1 else ''}">
        <div class="pack-img">
          <picture>
            <source type="image/avif" sizes="(max-width: 760px) 89vw, (max-width: 1540px) 29vw, 435px"
              srcset="{IMG}{p['image']}-small.avif 468w, {IMG}{p['image']}.avif 720w">
            <img width="720" height="476" loading="lazy" fetchpriority="low" decoding="async" src="{IMG}{p['image']}.webp" alt="">
          </picture>
          <span class="time">{icon('clock')}{p["time"]}</span>{badge}
        </div>
        <div class="pack-body">
          <div class="pack-title"><h3>{p['name']}</h3><strong>{p['price']} <small>DH</small></strong></div>
          <p>{p['subtitle']}</p>
          <ul>{items}</ul>
          {whatsapp(path,'packs','Réserver '+p['name'],p,'primary' if n==1 else 'ink')}
        </div>
      </article>""")
    caption = "Tarifs de base, déplacement à confirmer pour Bouskoura." if path == zone_url('bouskoura') else ""
    return f"""<section id="packs" class="wrap block plans">
  <div class="heading" id="tarifs">
    <h2>Nos formules<span>.</span></h2>
    <button type="button" class="compare" aria-haspopup="dialog" hidden>{icon('compare')}Comparer<span> les formules</span></button>
  </div>
{f'<p class="note">{caption}</p>' if caption else ''}
  <div class="cards">{''.join(markup)}</div>
  <p class="personalise">Envie de préciser votre quartier et votre voiture ? <a href="#reservation">Préparer ma demande {icon("down")}</a></p>
  {comparison(path)}
</section>"""


def comparison(path):
    rows = [
        ['Durée indicative', *(p['time'] for p in PACKS)],
        ['Intérieur', 'Aspiration et dépoussiérage', 'Aspiration minutieuse et plastiques', 'Shampouinage, cuir et traitement antibactérien'],
        ['Extérieur', 'Lavage moussant et vitres', 'Shampoing lustrant', 'Décontamination et cire'],
        ['Finition', 'Encadrements de vitres', 'Parfum offert', 'Cire protectrice'],
    ]
    header = ''.join(f'<th scope="col">{p["name"]}<b>{p["price"]} DH</b></th>' for p in PACKS)
    body = ''.join(f'<tr><th scope="row">{row[0]}</th>' + ''.join(f'<td>{c}</td>' for c in row[1:]) + '</tr>' for row in rows)
    foot = ''.join('<td>'+whatsapp(path, 'compare', 'Réserver', p, 'ink')+'</td>' for p in PACKS)
    return f"""<dialog id="compare" aria-labelledby="compare-title">
    <div class="heading"><h2 id="compare-title">Comparer les formules</h2>
      <form method="dialog"><button class="close" aria-label="Fermer">{icon("close")}</button></form>
    </div>
    <table><thead><tr><td></td>{header}</tr></thead><tbody>{body}</tbody>
    <tfoot><tr><td></td>{foot}</tr></tfoot></table>
  </dialog>"""


def booking(path):
    selected_zone = AREAS.get(path, ("",))[0]
    zones = [v[0] for v in ZONES.values()] + OTHERS
    options = ''.join(f'<option value="{z}" {"selected" if z == selected_zone else ""}>{z}</option>' for z in zones)
    cars = ''.join(f'<option value="{x}"></option>' for x in VEHICLES)
    services = ''.join(f'<option value="Lavage {p["name"]} - {p["price"]} DH" data-name="{p["name"]}" {"selected" if path == VIP and n == 2 else ""}>{p["name"]} — {p["price"]} DH</option>' for n, p in enumerate(PACKS))
    return f"""<section class="booking" id="reservation">
  <div class="wrap split block">
    <div class="steps">
      <p class="kicker">Comment ça marche</p>
      <h2>On vient à vous<span>.</span></h2>
      <ol>
        <li><h3>Choisissez votre formule</h3><p>Indiquez votre quartier et le modèle de votre voiture.</p></li>
        <li><h3>Envoyez votre demande</h3><p>Vérifiez le message dans WhatsApp. Notre équipe confirme le lieu et l’heure avec vous.</p></li>
        <li><h3>On lave votre voiture sur place</h3><p>On arrive avec le matériel et les produits. Vous réglez sur place après le lavage.</p></li>
      </ol>
    </div>
    <form id="booking-form" hidden>
      <h3>Préparer ma demande</h3>
      <label for="booking-pack">Formule</label>
      <select id="booking-pack" required>{services}</select>
      <label for="booking-quartier">Quartier</label>
      <select id="booking-quartier" aria-controls="other" required>
        <option value="" disabled {'selected' if not selected_zone else ''}>Choisissez votre quartier</option>
        {options}<option value="Autre">Autre quartier</option>
      </select>
      <div id="other" hidden>
        <label for="booking-other">Précisez votre quartier</label>
        <input id="booking-other" placeholder="Votre quartier" maxlength="80" autocomplete="address-level3" disabled>
      </div>
      <p id="zone-note" hidden>Le déplacement et le prix total seront confirmés selon votre adresse.</p>
      <label for="booking-vehicle">Marque et modèle</label>
      <input id="booking-vehicle" list="cars" maxlength="80" placeholder="Ex. Renault Clio" required>
      <datalist id="cars">{cars}</datalist>
      <button class="button primary" type="submit">{icon('wa')}Continuer sur WhatsApp</button>
      <small>Vous envoyez le message vous-même. Aucun paiement en ligne.</small>
    </form>
    <noscript>{whatsapp(path, 'booking', 'Réserver sur WhatsApp')}</noscript>
  </div>
</section>"""


def zones():
    cards = ''.join(f'<a href="{url}">{name}{icon("up")}</a>' for url, (name, _) in AREAS.items())
    return f"""<section class="wrap block split districts" id="zones">
    <div id="quartiers">
      <p class="kicker">Zones desservies</p>
      <h2>Votre quartier<span>.</span></h2>
      <p>On se déplace aussi à {', '.join(OTHERS[:-1])} et {OTHERS[-1]}. Pour une autre adresse, choisissez « Autre quartier » dans le formulaire.</p>
      <a class="text-link" href="{AREA}">Toutes les zones {icon('arrow')}</a>
    </div>
    <div class="zone-links">{cards}</div>
</section>"""


def details(path):
    if path == AREA:
        rows = ''.join(f'<details><summary>{name}{icon("plus")}</summary><p>{text}</p><a class="text-link" href="{url}">Réserver à {name} {icon("arrow")}</a></details>' for url, (name, text) in AREAS.items())
        return f"""<section id="zones" class="wrap split block">
        <div id="quartiers"><p class="kicker">Casablanca et alentours</p><h2>Choisissez votre quartier<span>.</span></h2>
        <p>Nous intervenons aussi à {', '.join(OTHERS)}. Pour une autre adresse, <a class="text-link" href="#reservation">précisez votre quartier</a>.</p></div>
        <div>{rows}</div></section>"""
    if path in AREAS:
        zone, detail = AREAS[path]
        label, title = "Accès et stationnement", "Votre lavage à " + zone
        copy = detail
    elif path == VIP:
        label, title = "Pack VIP Complet · 800 DH", "Le soin des tissus et du cuir"
        copy = "Nous shampouinons les sièges en tissu et les moquettes. Les surfaces en cuir reçoivent un soin adapté. Le traitement antibactérien fait partie du pack. À l’extérieur, le lavage et la décontamination précèdent la pose de cire. Prévoyez au moins 2 h 30, plus le séchage des textiles."
    elif path == INTERIOR:
        label, title = "Sièges, tapis et tableau de bord", "Quel soin pour votre habitacle ?"
        copy = "Pour les miettes et la poussière, choisissez Éclat. Pro Gold ajoute un soin des plastiques et un parfum d’habitacle. Si les sièges et les moquettes ont besoin d’un shampoing, choisissez VIP Complet et prévoyez un temps de séchage. Chaque formule inclut aussi l’extérieur."
    elif path == CITY:
        label, title = "Tarifs à Casablanca", "Que comprend le prix ?"
        copy = "Le déplacement dans Casablanca et le nettoyage intérieur et extérieur sont compris dans chaque formule. Éclat convient à l’entretien régulier. Pour les plastiques et le shampoing lustrant, choisissez Pro Gold. Pour le shampouinage des sièges et la cire, passez au VIP Complet."
    else:
        return ""
    return f"""<section class="wrap block explanation"><p class="kicker">{label}</p>
      <h2>{title}</h2><p>{copy}</p><a href="#reservation" class="text-link">Préparer mon rendez-vous {icon("arrow")}</a></section>"""


def services():
    return f"""<section id="services" class="wrap split block services">
  <div class="portrait" id="galerie-premium">
    <picture><source type="image/avif" srcset="{IMG}domicile.avif">
    <img width="720" height="476" loading="lazy" fetchpriority="low" decoding="async" src="{IMG}domicile.webp" alt="Illustration du séchage de la carrosserie à la microfibre"></picture>
  </div>
  <div id="pro-section">
    <p class="kicker">Nos prestations</p>
    <h2>De la carrosserie à l’habitacle<span>.</span></h2>
    <p>On choisit le shampoing, les soins et les microfibres selon la surface à nettoyer. Nos produits de lavage viennent d’Italie.</p>
    <a href="{INTERIOR}">Nettoyage intérieur {icon('up')}</a>
    <a href="{VIP}">Lavage VIP Complet {icon('up')}</a>
  </div>
</section>"""


def questions(faq):
    accordions = ''.join(f'<details><summary>{q}{icon("plus")}</summary><p>{a}</p></details>' for q, a in faq)
    return f"""<section class="wrap block split faq" id="faq">
    <div>
      <p class="kicker">FAQ</p><h2>Questions fréquentes<span>.</span></h2>
      <p>Une autre question ? Appelez-nous au</p>{phone('faq')}
    </div>
    <div>{accordions}</div>
</section>"""


def footer(path):
    return f"""<footer id="contact"><div class="wrap">
  <div class="foot-top">
    <div>{brand()}<p>Casablanca, Maroc · Tous les jours de 8h à 20h</p></div>
    {phone('footer')}
    {whatsapp(path, 'footer', 'Réserver sur WhatsApp')}
  </div>
  <nav aria-label="Pied de page">
    <a href="{CITY}">Tarifs à Casablanca</a><a href="{AREA}">Zones desservies</a>
    <a href="{INTERIOR}">Nettoyage intérieur</a><a href="{VIP}">Lavage complet</a>
    <a href="/support.html">Assistance</a><a href="/confidentialite.html">Confidentialité de l’application</a>
  </nav>
  <div class="credits"><span>© 2026 Lavage Daba</span><span>Visuels d’illustration</span></div>
</div></footer>
<nav class="quick" aria-label="Réservation rapide" hidden>
  {phone('sticky', 'Appeler')}
  {whatsapp(path,'sticky','<span>Réserver sur WhatsApp</span>')}
</nav>"""


def render(path):
    faq = list(QUESTIONS)
    if path in AREAS:
        name, _ = AREAS[path]
        faq.insert(0, (f"Comment réserver un lavage à {name} ?", f"Sur cette page, {name} est déjà sélectionné dans le formulaire. Choisissez une formule, indiquez la marque et le modèle, puis précisez votre emplacement et le créneau souhaité dans WhatsApp."))
    if path == INTERIOR:
        faq.insert(0, ("Peut-on réserver uniquement l’intérieur ?", "Les trois formules incluent le nettoyage intérieur et extérieur. L’intérieur seul n’est pas proposé comme prestation séparée sur le site."))
    if path == VIP:
        faq.insert(0, ("Le pack VIP comprend-il un polissage ?", "La finition comprend une cire protectrice. Elle ne corrige pas les rayures et ne remplace pas un polissage mécanique."))
    return f"""{page_head(path, faq)}
<body id="accueil" class="{'home' if path == '/' else 'local'}">
{sprite()}
<a class="skip" href="#packs">Aller aux formules</a>
{header(path)}
<main>
{hero(path)}
{details(path) if path == AREA else ''}
{packs(path)}
{details(path) if path != AREA else ''}
{booking(path)}
{services()}
{zones() if path != AREA else ''}
{questions(faq)}
</main>
{footer(path)}
</body>
</html>
"""


if __name__ == "__main__":
    for path in PAGES:
        destination = ROOT / path.strip("/") / "index.html"
        destination.parent.mkdir(exist_ok=True)
        destination.write_text(render(path), encoding="utf-8")
