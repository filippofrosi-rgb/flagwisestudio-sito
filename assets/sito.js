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

  // iscrizione alla newsletter: il modulo invia a Brevo, che manda l'email di doppia conferma
  document.querySelectorAll("form.news").forEach((f) => {
    const esito = f.querySelector(".news-esito"), campo = f.querySelector('input[name="EMAIL"]'), testoBase = esito.innerHTML;
    f.addEventListener("submit", async (e) => {
      e.preventDefault();
      const email = campo.value.trim();
      esito.classList.remove("ok", "err");
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) { esito.classList.add("err"); esito.textContent = "Controlla l'indirizzo email."; campo.focus(); return; }
      if (f.querySelector('input[name="email_address_check"]').value) return; // compilato solo dai programmi automatici
      const btn = f.querySelector("button"); btn.disabled = true;
      try {
        await fetch(f.action, { method: "POST", mode: "no-cors", body: new FormData(f) });
        esito.classList.add("ok");
        esito.innerHTML = "Fatto! Ti abbiamo scritto a <b></b>: apri l'email e conferma l'iscrizione. Se non la trovi, guarda nella posta indesiderata.";
        esito.querySelector("b").textContent = email;
        f.reset(); conta("newsletter-iscrizione", { pagina: location.pathname });
      } catch (err) {
        esito.classList.add("err");
        esito.innerHTML = "Non è stato possibile iscriverti adesso: riprova tra poco o scrivi a <a href=\"mailto:info@flagwisestudio.com\">info@flagwisestudio.com</a>.";
      } finally { btn.disabled = false; }
    });
    campo.addEventListener("input", () => { if (esito.classList.contains("err")) { esito.classList.remove("err"); esito.innerHTML = testoBase; } });
  });
})();
