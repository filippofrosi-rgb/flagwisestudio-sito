#!/usr/bin/env python3
"""Costruisce le pagine del sito: testata e piede comuni + il contenuto di pagine/<nome>.html.
Uso: python3 strumenti/costruisci.py   (scrive <nome>.html nella cartella principale)
Ogni file in pagine/ inizia con tre righe:  titolo | descrizione | voce del menu attiva (o vuota)."""
import pathlib, html

RADICE = pathlib.Path(__file__).resolve().parent.parent
MENU = [("index", "Home"), ("funzioni", "Funzioni"), ("per-chi", "Per chi"), ("prezzo", "Prezzo"), ("storia", "La storia"), ("testimonial", "Diventa testimonial"), ("assistenza", "Assistenza")]
STORE = '<a class="btn pri" href="prezzo.html#store">Provalo 30 giorni gratis</a>'
# statistiche senza cookie (Umami Cloud, server UE) e modulo della newsletter (Brevo, doppia conferma)
UMAMI = '<script defer src="https://cloud.umami.is/script.js" data-website-id="45bb6649-859d-4a66-8a20-f7194461d62a" data-domains="flagwisestudio.com"></script>'
BREVO = "https://e17cc4b3.sibforms.com/serve/MUIFAEfja4JIWc0eBVrf58a7m4DWOOIjW8EdJo2QLl92XM_K5w8C9TlEAOAG01vcjWr9PvqpFMoaUE7we-vlSoOp-nztEkVyKc6k1geGmftR6l8AxZ-bOWel5yjHbzn_LVMvqk0exegKOPvwTp3v4oM-KWYdDEIHW_WBiQlXjWgegqvj9I0upN5_2sNdswKzWVFfqVaru0lvO_O6MA=="

TESTA = """<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titolo}</title>
<meta name="claude:search" content="Sito di Flagwise Studio, file manager per Windows per professionisti: classificazione di file e cartelle, scadenze, calendario, editor PDF e assistente Trinity. Pagine con testata scura blu notte, schermate del programma, prezzo e assistenza. Sito di presentazione di un software, landing page.">
<meta name="description" content="{descr}">
<link rel="icon" href="logo.svg" type="image/svg+xml">
<link rel="preload" href="assets/font/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/sito.css">
{umami}
<script defer src="assets/sito.js"></script>
</head>
<body>
<header class="top"><div class="wrap">
  <a class="logo" href="index.html"><img src="logo.svg" alt="" width="34" height="34">Flagwise <span>Studio</span></a>
  <nav aria-label="Menu principale">{menu}</nav>
  {store}
  <details class="menu"><summary aria-label="Apri il menu">Menu</summary><nav aria-label="Menu">{menu}</nav></details>
</div></header>
<main>
"""

PIEDE = """</main>
<footer class="piede band"><div class="wrap">
  <form class="news" action="{brevo}" method="post" novalidate>
    <div><h3>La newsletter di Flagwise Studio</h3><p>Una email al mese: novità del programma, un consiglio pratico per tenere in ordine lo studio, e l'avviso quando esce sul Microsoft Store.</p></div>
    <div class="news-campi">
      <label class="vis" for="newsEmail">Il tuo indirizzo email</label>
      <div class="news-riga"><input id="newsEmail" type="email" name="EMAIL" autocomplete="email" placeholder="nome@studio.it" required><button class="btn pri" type="submit">Iscriviti</button></div>
      <input class="nascosto" type="text" name="email_address_check" value="" tabindex="-1" autocomplete="off" aria-hidden="true">
      <input type="hidden" name="locale" value="it"><input type="hidden" name="html_type" value="simple">
      <p class="news-esito" role="status">Ti arriva un'email per confermare l'iscrizione. Puoi cancellarti quando vuoi con il link in fondo a ogni newsletter. <a href="privacy.html#newsletter">Privacy</a></p>
    </div>
  </form>
  <div><a class="logo" href="index.html"><img src="logo.svg" alt="" width="34" height="34">Flagwise <span>Studio</span></a>
    <p style="margin-top:12px">Il file manager per chi lavora tra pratiche, clienti e scadenze. Tutto sul tuo PC.</p></div>
  <div><h3>Flagwise Studio</h3><a href="funzioni.html">Funzioni</a><a href="prezzo.html">Prezzo e requisiti</a><a href="storia.html">Com'è nato</a><a href="per-chi.html">Per chi</a><a href="novita.html">In arrivo</a><a href="testimonial.html">Diventa testimonial</a></div>
  <div><h3>Dallo stesso autore</h3><a href="exscribo.html">Exscribo Studio</a><h3 style="margin-top:18px">Aiuto</h3><a href="assistenza.html">Assistenza e manuale</a><a href="mailto:support@flagwisestudio.com">support@flagwisestudio.com</a><a href="mailto:info@flagwisestudio.com">info@flagwisestudio.com</a></div>
  <div><h3>Note legali</h3><a href="privacy.html">Informativa sulla privacy</a><a href="termini.html">Termini di utilizzo</a><a href="licenze.html">Licenze di terze parti</a></div>
  <p class="fine">© {anno} Filippo Frosi · Flagwise Studio. Questo sito non usa cookie: contiamo le visite in forma anonima. Microsoft, Windows, Outlook e Microsoft 365 sono marchi di Microsoft Corporation.</p>
</div></footer>
</body>
</html>
"""

def costruisci():
    for f in sorted((RADICE / "pagine").glob("*.html")):
        righe = f.read_text(encoding="utf-8").split("\n")
        titolo, descr, attiva = (r.strip() for r in righe[:3])
        corpo = "\n".join(righe[3:])
        menu = "".join(f'<a href="{n}.html"{" aria-current=page" if n == attiva else ""}>{t}</a>' for n, t in MENU)
        pagina = TESTA.format(titolo=html.escape(titolo), descr=html.escape(descr), menu=menu, store=STORE, umami=UMAMI) + corpo + PIEDE.format(anno=2026, brevo=BREVO)
        (RADICE / f.name).write_text(pagina, encoding="utf-8")
        print("scritta", f.name)

if __name__ == "__main__":
    costruisci()
