#!/usr/bin/env python3
"""Costruisce le pagine del sito in tutte le lingue: testata e piede comuni + il contenuto della pagina.
Uso: python3 strumenti/costruisci.py
- Italiano: pagine/<nome>.html  ->  <nome>.html nella cartella principale
- Altre lingue: pagine/<lingua>/<nome>.html  ->  <lingua>/<nome>.html (stessi nomi dei file in tutte le lingue)
Ogni file di pagina inizia con tre righe:  titolo | descrizione | voce del menu attiva (o vuota).
I testi comuni (menu, piede, newsletter) sono nel dizionario T qui sotto."""
import pathlib, html, re

RADICE = pathlib.Path(__file__).resolve().parent.parent
SITO = "https://flagwisestudio.com"
LINGUE = ["it", "en", "de", "es", "fr"]
HL = {"it": "it-IT", "en": "en-US", "de": "de-DE", "es": "es-ES", "fr": "fr-FR"}
NOMI_LINGUA = {"it": "Italiano", "en": "English", "de": "Deutsch", "es": "Español", "fr": "Français"}
# statistiche senza cookie (Umami Cloud, server UE)
UMAMI = '<script defer src="https://cloud.umami.is/script.js" data-website-id="45bb6649-859d-4a66-8a20-f7194461d62a" data-domains="flagwisestudio.com"></script>'
# moduli della newsletter (Brevo, doppia conferma): uno per lingua, ognuno con la sua email di conferma
BREVO = {
    "it": "https://e17cc4b3.sibforms.com/serve/MUIFAEfja4JIWc0eBVrf58a7m4DWOOIjW8EdJo2QLl92XM_K5w8C9TlEAOAG01vcjWr9PvqpFMoaUE7we-vlSoOp-nztEkVyKc6k1geGmftR6l8AxZ-bOWel5yjHbzn_LVMvqk0exegKOPvwTp3v4oM-KWYdDEIHW_WBiQlXjWgegqvj9I0upN5_2sNdswKzWVFfqVaru0lvO_O6MA==",
    "en": "https://e17cc4b3.sibforms.com/serve/MUIFAO2xo2l9v_YwW_wlvGTQfuuVNLlA4FxOeNOpQaUQV2YYYaVYu-xZzQ6x14vowTDjMjP3lBd5zm26_9v5-fIAx4bBbQDtmR3Ugt24VMFO6Jycxbzl4PJJcGNETsb3HpxX8veT8pH3HW8CjKpDd26A7fpdLbQ4g0ASdU0hSyroF5Ci2nMrWvwGscw1EFLEOx-ON9aEkDq0FsUhtQ==",
    "de": "https://e17cc4b3.sibforms.com/serve/MUIFAFG06Y09ftJzUTgolHl0Bu3U0Ixu1AW5anA-2hsBZ5EYckRUvB713Gtnv1avC2q7NsYxtyXb9uy_TtepyO7xEkWeb9y6CX7N6RvhNAcDIozZtKeFZKdO96bJk-_94EIOxCL3SHvChN6F6p77X0El4LBE1mZcb3LUC-Rh1iXXdsehR_qS62fYZGghzu4KPbhlQOVyrwY3ePr6UA==",
    "es": "https://e17cc4b3.sibforms.com/serve/MUIFAKujogpdmZDaGOE-d93WcHfoiTKrmdO2sj2m51_k-m-EzaRd-dei1-aRRb9Dp0X2eali16rTKtExJvzTKPsBvZOeEeVBfUaZNwajqTVKNxNZ9EgkM9lQWBl_z0_nERuyZ1X7b7KyqrlqPe62hw6_2C4qY-dLzyixbyTo6_aHsc4XnKKMskBRYGrsftXoK6gTNpgXaG7-fFvQwg==",
    "fr": "https://e17cc4b3.sibforms.com/serve/MUIFAGmm_PlwnQcGXPaB5W5Onm3grtBltXxz_RYKc46bpFV1Eyea5eKDXPYaYLewtyhSFxsc4TCZlfaqB8CE5OJhwpIrXbl7plVIKssBo5FDoooXq8l49gJHg_p_vnbXsNbBITupyvyFiiabz9acYN1Z3GlHXoNTRAmTcoTIuE-7jLXYACcrl8JRiTv56koAh6nqPwXmGh5RuRJL1w==",
}

T = {
    "it": dict(
        menu=[("index", "Home"), ("funzioni", "Funzioni"), ("per-chi", "Per chi"), ("prezzo", "Prezzo"), ("storia", "La storia"), ("testimonial", "Diventa testimonial"), ("assistenza", "Assistenza")],
        prova="Provalo 30 giorni gratis", apri_menu="Apri il menu", menu_lbl="Menu", menu_princ="Menu principale", lingua_lbl="Lingua",
        news_tit="La newsletter di Flagwise Studio",
        news_txt="Una email al mese: novità del programma, un consiglio pratico per tenere in ordine lo studio, e l'avviso quando esce sul Microsoft Store.",
        news_lbl="Il tuo indirizzo email", news_ph="nome@studio.it", news_btn="Iscriviti",
        news_nota="Ti arriva un'email per confermare l'iscrizione. Puoi cancellarti quando vuoi con il link in fondo a ogni newsletter.",
        privacy="Privacy",
        slogan="Il file manager per chi lavora tra pratiche, clienti e scadenze. Tutto sul tuo PC.",
        p_funz="Funzioni", p_prezzo="Prezzo e requisiti", p_storia="Com'è nato", p_perchi="Per chi", p_novita="In arrivo", p_test="Diventa testimonial",
        autore="Dallo stesso autore", aiuto="Aiuto", p_assist="Assistenza e manuale",
        legali="Note legali", p_priv="Informativa sulla privacy", p_term="Termini di utilizzo", p_lic="Licenze di terze parti",
        fine="Questo sito non usa cookie: contiamo le visite in forma anonima. Microsoft, Windows, Outlook e Microsoft 365 sono marchi di Microsoft Corporation.",
        search="Sito di Flagwise Studio, file manager per Windows per professionisti: classificazione di file e cartelle, scadenze, calendario, editor PDF e assistente Trinity. Pagine con testata scura blu notte, schermate del programma, prezzo e assistenza. Sito di presentazione di un software, landing page.",
    ),
    "en": dict(
        menu=[("index", "Home"), ("funzioni", "Features"), ("per-chi", "Who it's for"), ("prezzo", "Pricing"), ("storia", "The story"), ("testimonial", "Become a testimonial"), ("assistenza", "Support")],
        prova="Try it free for 30 days", apri_menu="Open the menu", menu_lbl="Menu", menu_princ="Main menu", lingua_lbl="Language",
        news_tit="The Flagwise Studio newsletter",
        news_txt="One email a month: what's new in the app, a practical tip for keeping your office organised, and a heads-up when it's out on the Microsoft Store.",
        news_lbl="Your email address", news_ph="name@company.com", news_btn="Subscribe",
        news_nota="You'll get an email to confirm your subscription. You can unsubscribe at any time with the link at the bottom of every newsletter.",
        privacy="Privacy",
        slogan="The file manager for people who juggle cases, clients and deadlines. Everything stays on your PC.",
        p_funz="Features", p_prezzo="Pricing and requirements", p_storia="How it started", p_perchi="Who it's for", p_novita="Coming soon", p_test="Become a testimonial",
        autore="From the same developer", aiuto="Help", p_assist="Support and manual",
        legali="Legal", p_priv="Privacy policy", p_term="Terms of use", p_lic="Third-party licences",
        fine="This website uses no cookies: visits are counted anonymously. Microsoft, Windows, Outlook and Microsoft 365 are trademarks of Microsoft Corporation.",
        search="Website of Flagwise Studio, a Windows file manager for professionals: tagging of files and folders, deadlines, calendar, PDF editor and the Trinity assistant. Pages with a dark navy header, screenshots of the app, pricing and support. Software product website, landing page.",
    ),
    "de": dict(
        menu=[("index", "Start"), ("funzioni", "Funktionen"), ("per-chi", "Für wen"), ("prezzo", "Preis"), ("storia", "Die Geschichte"), ("testimonial", "Referenz werden"), ("assistenza", "Support")],
        prova="30 Tage kostenlos testen", apri_menu="Menü öffnen", menu_lbl="Menü", menu_princ="Hauptmenü", lingua_lbl="Sprache",
        news_tit="Der Newsletter von Flagwise Studio",
        news_txt="Eine E-Mail im Monat: Neuigkeiten aus dem Programm, ein praktischer Tipp für ein ordentliches Büro und Bescheid, sobald es im Microsoft Store erscheint.",
        news_lbl="Ihre E-Mail-Adresse", news_ph="name@kanzlei.de", news_btn="Anmelden",
        news_nota="Sie erhalten eine E-Mail, um die Anmeldung zu bestätigen. Abmelden können Sie sich jederzeit über den Link am Ende jedes Newsletters.",
        privacy="Datenschutz",
        slogan="Der Dateimanager für alle, die mit Akten, Mandanten und Fristen arbeiten. Alles bleibt auf Ihrem PC.",
        p_funz="Funktionen", p_prezzo="Preis und Systemanforderungen", p_storia="Wie alles begann", p_perchi="Für wen", p_novita="Demnächst", p_test="Referenz werden",
        autore="Vom selben Entwickler", aiuto="Hilfe", p_assist="Support und Handbuch",
        legali="Rechtliches", p_priv="Datenschutzerklärung", p_term="Nutzungsbedingungen", p_lic="Lizenzen von Drittanbietern",
        fine="Diese Website verwendet keine Cookies: Besuche werden anonym gezählt. Microsoft, Windows, Outlook und Microsoft 365 sind Marken der Microsoft Corporation.",
        search="Website von Flagwise Studio, einem Dateimanager für Windows für Freiberufler und Kanzleien: Kennzeichnung von Dateien und Ordnern, Fristen, Kalender, PDF-Editor und Assistent Trinity. Seiten mit dunkelblauer Kopfzeile, Bildschirmfotos, Preis und Support. Produktwebsite für Software, Landingpage.",
    ),
    "es": dict(
        menu=[("index", "Inicio"), ("funzioni", "Funciones"), ("per-chi", "Para quién"), ("prezzo", "Precio"), ("storia", "La historia"), ("testimonial", "Sé testimonio"), ("assistenza", "Asistencia")],
        prova="Pruébalo gratis 30 días", apri_menu="Abrir el menú", menu_lbl="Menú", menu_princ="Menú principal", lingua_lbl="Idioma",
        news_tit="La newsletter de Flagwise Studio",
        news_txt="Un email al mes: novedades del programa, un consejo práctico para tener el despacho en orden y el aviso cuando salga en Microsoft Store.",
        news_lbl="Tu dirección de email", news_ph="nombre@despacho.es", news_btn="Suscribirme",
        news_nota="Recibirás un email para confirmar la suscripción. Puedes darte de baja cuando quieras con el enlace al final de cada newsletter.",
        privacy="Privacidad",
        slogan="El gestor de archivos para quien trabaja entre expedientes, clientes y plazos. Todo en tu PC.",
        p_funz="Funciones", p_prezzo="Precio y requisitos", p_storia="Cómo nació", p_perchi="Para quién", p_novita="Próximamente", p_test="Sé testimonio",
        autore="Del mismo autor", aiuto="Ayuda", p_assist="Asistencia y manual",
        legali="Aviso legal", p_priv="Política de privacidad", p_term="Condiciones de uso", p_lic="Licencias de terceros",
        fine="Este sitio no usa cookies: contamos las visitas de forma anónima. Microsoft, Windows, Outlook y Microsoft 365 son marcas de Microsoft Corporation.",
        search="Sitio de Flagwise Studio, gestor de archivos para Windows para profesionales: clasificación de archivos y carpetas, plazos, calendario, editor de PDF y asistente Trinity. Páginas con cabecera azul noche, capturas del programa, precio y asistencia. Sitio de presentación de un software, landing page.",
    ),
    "fr": dict(
        menu=[("index", "Accueil"), ("funzioni", "Fonctions"), ("per-chi", "Pour qui"), ("prezzo", "Prix"), ("storia", "L'histoire"), ("testimonial", "Devenir témoin"), ("assistenza", "Assistance")],
        prova="Essayez-le 30 jours gratuitement", apri_menu="Ouvrir le menu", menu_lbl="Menu", menu_princ="Menu principal", lingua_lbl="Langue",
        news_tit="La newsletter de Flagwise Studio",
        news_txt="Un e-mail par mois : les nouveautés du logiciel, un conseil pratique pour garder le cabinet en ordre, et l'annonce de sa sortie sur le Microsoft Store.",
        news_lbl="Votre adresse e-mail", news_ph="nom@cabinet.fr", news_btn="S'inscrire",
        news_nota="Vous recevrez un e-mail pour confirmer l'inscription. Vous pouvez vous désinscrire à tout moment grâce au lien en bas de chaque newsletter.",
        privacy="Confidentialité",
        slogan="Le gestionnaire de fichiers pour ceux qui jonglent entre dossiers, clients et échéances. Tout reste sur votre PC.",
        p_funz="Fonctions", p_prezzo="Prix et configuration requise", p_storia="Comment il est né", p_perchi="Pour qui", p_novita="Bientôt", p_test="Devenir témoin",
        autore="Du même auteur", aiuto="Aide", p_assist="Assistance et manuel",
        legali="Mentions légales", p_priv="Politique de confidentialité", p_term="Conditions d'utilisation", p_lic="Licences tierces",
        fine="Ce site n'utilise pas de cookies : les visites sont comptées de façon anonyme. Microsoft, Windows, Outlook et Microsoft 365 sont des marques de Microsoft Corporation.",
        search="Site de Flagwise Studio, gestionnaire de fichiers pour Windows destiné aux professionnels : classement des fichiers et dossiers, échéances, calendrier, éditeur PDF et assistant Trinity. Pages avec en-tête bleu nuit, captures du logiciel, prix et assistance. Site de présentation d'un logiciel, landing page.",
    ),
}

TESTA = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titolo}</title>
<meta name="claude:search" content="{search}">
<meta name="description" content="{descr}">
<link rel="canonical" href="{canon}">
{alternate}
<link rel="icon" href="{p}logo.svg" type="image/svg+xml">
<link rel="preload" href="{p}assets/font/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}assets/sito.css">
{umami}
<script defer src="{p}assets/sito.js"></script>
</head>
<body>
<header class="top"><div class="wrap">
  <a class="logo" href="index.html"><img src="{p}logo.svg" alt="" width="34" height="34">Flagwise <span>Studio</span></a>
  <nav aria-label="{menu_princ}">{menu}</nav>
  {store}
  {lingue}
  <details class="menu"><summary aria-label="{apri_menu}">{menu_lbl}</summary><nav aria-label="{menu_lbl}">{menu}{lingue_m}</nav></details>
</div></header>
<main>
"""

PIEDE = """</main>
<footer class="piede band"><div class="wrap">
  <form class="news" action="{brevo}" method="post" novalidate>
    <div><h3>{news_tit}</h3><p>{news_txt}</p></div>
    <div class="news-campi">
      <label class="vis" for="newsEmail">{news_lbl}</label>
      <div class="news-riga"><input id="newsEmail" type="email" name="EMAIL" autocomplete="email" placeholder="{news_ph}" required><button class="btn pri" type="submit">{news_btn}</button></div>
      <input class="nascosto" type="text" name="email_address_check" value="" tabindex="-1" autocomplete="off" aria-hidden="true">
      <input type="hidden" name="locale" value="{lang}"><input type="hidden" name="LINGUA" value="{lang}"><input type="hidden" name="html_type" value="simple">
      <p class="news-esito" role="status">{news_nota} <a href="privacy.html#newsletter">{privacy}</a></p>
    </div>
  </form>
  <div><a class="logo" href="index.html"><img src="{p}logo.svg" alt="" width="34" height="34">Flagwise <span>Studio</span></a>
    <p style="margin-top:12px">{slogan}</p></div>
  <div><h3>Flagwise Studio</h3><a href="funzioni.html">{p_funz}</a><a href="prezzo.html">{p_prezzo}</a><a href="storia.html">{p_storia}</a><a href="per-chi.html">{p_perchi}</a><a href="novita.html">{p_novita}</a><a href="testimonial.html">{p_test}</a></div>
  <div><h3>{autore}</h3><a href="exscribo.html">Exscribo Studio</a><h3 style="margin-top:18px">{aiuto}</h3><a href="assistenza.html">{p_assist}</a><a href="mailto:support@flagwisestudio.com">support@flagwisestudio.com</a><a href="mailto:info@flagwisestudio.com">info@flagwisestudio.com</a></div>
  <div><h3>{legali}</h3><a href="privacy.html">{p_priv}</a><a href="termini.html">{p_term}</a><a href="licenze.html">{p_lic}</a></div>
  <p class="fine">© {anno} Filippo Frosi · Flagwise Studio. {fine}</p>
</div></footer>
</body>
</html>
"""


def url(lang, nome):
    """Indirizzo pubblico di una pagina (la home senza index.html)."""
    base = SITO + "/" + ("" if lang == "it" else lang + "/")
    return base if nome == "index" else base + nome + ".html"


def rel(da, a, nome):
    """Link relativo dalla lingua `da` alla stessa pagina nella lingua `a`."""
    f = nome + ".html"
    if da == a:
        return f
    if da == "it":
        return f"{a}/{f}"
    return f"../{f}" if a == "it" else f"../{a}/{f}"


def sorgente(lang, nome):
    return RADICE / "pagine" / (f"{nome}.html" if lang == "it" else f"{lang}/{nome}.html")


def costruisci():
    nomi = sorted(f.stem for f in (RADICE / "pagine").glob("*.html"))
    disponibili = {n: [l for l in LINGUE if sorgente(l, n).exists()] for n in nomi}
    mappa = []
    for lang in LINGUE:
        t = T[lang]
        p = "" if lang == "it" else "../"
        uscita = RADICE if lang == "it" else RADICE / lang
        uscita.mkdir(exist_ok=True)
        for nome in nomi:
            f = sorgente(lang, nome)
            if not f.exists():
                continue
            righe = f.read_text(encoding="utf-8").split("\n")
            titolo, descr, attiva = (r.strip() for r in righe[:3])
            corpo = "\n".join(righe[3:])
            if p:  # le pagine nelle cartelle delle lingue usano le risorse della cartella principale
                corpo = re.sub(r'((?:src|href|poster)=")(assets/|logo\.svg)', r"\1" + p + r"\2", corpo)
            menu = "".join(f'<a href="{n}.html"{" aria-current=page" if n == attiva else ""}>{tt}</a>' for n, tt in t["menu"])
            store = f'<a class="btn pri" href="https://apps.microsoft.com/detail/9PKV0NN7ZDCV?hl={HL[lang]}">{t["prova"]}</a>'
            ling = disponibili[nome]
            voci = "".join(
                f'<a href="{rel(lang, l, nome)}" hreflang="{l}" lang="{l}"' + (' aria-current="true"' if l == lang else "") + f' title="{NOMI_LINGUA[l]}">{l.upper()}</a>'
                for l in ling)
            voci_m = "".join(
                f'<a href="{rel(lang, l, nome)}" hreflang="{l}" lang="{l}"' + (' aria-current="true"' if l == lang else "") + f'>{NOMI_LINGUA[l]}</a>'
                for l in ling)
            lingue = f'<nav class="lingue" aria-label="{t["lingua_lbl"]}">{voci}</nav>' if len(ling) > 1 else ""
            alternate = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{url(l, nome)}">' for l in ling)
            if len(ling) > 1:
                alternate += f'\n<link rel="alternate" hreflang="x-default" href="{url("en" if "en" in ling else "it", nome)}">'
            pagina = TESTA.format(lang=lang, titolo=html.escape(titolo), descr=html.escape(descr), search=html.escape(t["search"]),
                                  canon=url(lang, nome), alternate=alternate, p=p, umami=UMAMI, menu=menu, store=store,
                                  lingue=lingue, lingue_m=(f'<div class="lingue-m" role="group" aria-label="{t["lingua_lbl"]}">{voci_m}</div>' if len(ling) > 1 else ""), menu_princ=t["menu_princ"],
                                  apri_menu=t["apri_menu"], menu_lbl=t["menu_lbl"], lingua_lbl=t["lingua_lbl"])
            pagina += corpo + PIEDE.format(anno=2026, brevo=BREVO.get(lang, BREVO["it"]), lang=lang, p=p, **{k: v for k, v in t.items() if k != "menu"})
            (uscita / f.name).write_text(pagina, encoding="utf-8")
            if nome != "iscrizione-confermata":
                mappa.append((lang, nome, ling))
            print("scritta", (f.name if lang == "it" else f"{lang}/{f.name}"))
    # mappa del sito per i motori di ricerca, con le versioni nelle altre lingue
    x = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for lang, nome, ling in mappa:
        x.append(f"  <url><loc>{url(lang, nome)}</loc>")
        for l in ling:
            x.append(f'    <xhtml:link rel="alternate" hreflang="{l}" href="{url(l, nome)}"/>')
        x.append("  </url>")
    x.append("</urlset>")
    (RADICE / "sitemap.xml").write_text("\n".join(x) + "\n", encoding="utf-8")
    (RADICE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITO}/sitemap.xml\n", encoding="utf-8")
    print("scritte sitemap.xml e robots.txt")


if __name__ == "__main__":
    costruisci()
