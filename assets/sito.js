/* Flagwise Studio — script comune del sito: newsletter (Brevo) e conteggio anonimo dei clic (Umami, senza cookie). */
(function () {
  const conta = (nome, dati) => { try { if (window.umami) window.umami.track(nome, dati); } catch (e) {} };
  window.fwConta = conta;

  // clic verso la prova e verso il Microsoft Store
  document.addEventListener("click", (e) => {
    const a = e.target.closest && e.target.closest("a[href]");
    if (!a) return;
    const h = a.getAttribute("href");
    if (h.includes("apps.microsoft.com")) conta("store-apri", { pagina: location.pathname });
    else if (h.includes("#store")) conta("prova-gratis", { pagina: location.pathname });
  });

  // messaggi della newsletter nella lingua della pagina
  const L = (document.documentElement.lang || "it").slice(0, 2);
  const M = {
    it: { email: "Controlla l'indirizzo email.", ok: "Fatto! Ti abbiamo scritto a <b></b>: apri l'email e conferma l'iscrizione. Se non la trovi, guarda nella posta indesiderata.", err: "Non è stato possibile iscriverti adesso: riprova tra poco o scrivi a <a href=\"mailto:info@flagwisestudio.com\">info@flagwisestudio.com</a>." },
    en: { email: "Please check the email address.", ok: "Done! We've emailed <b></b>: open the email and confirm your subscription. If you can't find it, check your junk folder.", err: "We couldn't subscribe you right now: please try again shortly or write to <a href=\"mailto:info@flagwisestudio.com\">info@flagwisestudio.com</a>." },
    de: { email: "Bitte prüfen Sie die E-Mail-Adresse.", ok: "Fertig! Wir haben an <b></b> geschrieben: Öffnen Sie die E-Mail und bestätigen Sie die Anmeldung. Falls Sie sie nicht finden, sehen Sie im Spam-Ordner nach.", err: "Die Anmeldung hat gerade nicht geklappt: Versuchen Sie es gleich noch einmal oder schreiben Sie an <a href=\"mailto:info@flagwisestudio.com\">info@flagwisestudio.com</a>." },
    es: { email: "Revisa la dirección de email.", ok: "¡Listo! Te hemos escrito a <b></b>: abre el email y confirma la suscripción. Si no lo encuentras, mira en la carpeta de spam.", err: "No ha sido posible suscribirte ahora: inténtalo de nuevo en un momento o escribe a <a href=\"mailto:info@flagwisestudio.com\">info@flagwisestudio.com</a>." },
    fr: { email: "Vérifiez l'adresse e-mail.", ok: "C'est fait ! Nous avons écrit à <b></b> : ouvrez l'e-mail et confirmez l'inscription. Si vous ne le trouvez pas, regardez dans les courriers indésirables.", err: "L'inscription n'a pas pu être faite pour le moment : réessayez dans un instant ou écrivez à <a href=\"mailto:info@flagwisestudio.com\">info@flagwisestudio.com</a>." },
  };
  const msg = M[L] || M.it;

  // iscrizione alla newsletter: il modulo invia a Brevo, che manda l'email di doppia conferma
  document.querySelectorAll("form.news").forEach((f) => {
    const esito = f.querySelector(".news-esito"), campo = f.querySelector('input[name="EMAIL"]'), testoBase = esito.innerHTML;
    f.addEventListener("submit", async (e) => {
      e.preventDefault();
      const email = campo.value.trim();
      esito.classList.remove("ok", "err");
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) { esito.classList.add("err"); esito.textContent = msg.email; campo.focus(); return; }
      if (f.querySelector('input[name="email_address_check"]').value) return; // compilato solo dai programmi automatici
      const btn = f.querySelector("button"); btn.disabled = true;
      try {
        await fetch(f.action, { method: "POST", mode: "no-cors", body: new FormData(f) });
        esito.classList.add("ok");
        esito.innerHTML = msg.ok;
        esito.querySelector("b").textContent = email;
        f.reset(); conta("newsletter-iscrizione", { pagina: location.pathname, lingua: L });
      } catch (err) {
        esito.classList.add("err");
        esito.innerHTML = msg.err;
      } finally { btn.disabled = false; }
    });
    campo.addEventListener("input", () => { if (esito.classList.contains("err")) { esito.classList.remove("err"); esito.innerHTML = testoBase; } });
  });
})();
