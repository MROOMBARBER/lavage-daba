(() => {
  "use strict";
  const get = selector => document.querySelector(selector);

  // Only send business events. No vehicle, neighbourhood or message content.
  let entry = location.pathname;
  try {
    entry = sessionStorage.getItem("ld-entry") || entry;
    sessionStorage.setItem("ld-entry", entry);
  } catch { /* Storage is optional, including in private browsing. */ }

  function track(event, source, pack) {
    const info = { cta_location: source, page_path: location.pathname, entry_path: entry };
    if (pack) info.pack = pack;
    try {
      if (typeof window.gtag === "function") window.gtag("event", event, info);
      else (window.dataLayer ||= []).push({ event, ...info });
    } catch { /* Booking works even if a tag is unavailable. */ }
  }
  document.addEventListener("click", event => {
    const link = event.target.closest("a[data-cta]");
    if (!link) return;
    if (link.hostname === "wa.me") track("whatsapp_click", link.dataset.cta, link.dataset.pack);
    if (link.protocol === "tel:") track("phone_click", link.dataset.cta);
  }, true);

  const menu = get(".menu");
  const nav = get("#nav");
  function showMenu(open) {
    nav.classList.toggle("open", open);
    menu.setAttribute("aria-expanded", String(open));
  }
  menu.hidden = false;
  menu.addEventListener("click", () => {
    const open = !nav.classList.contains("open");
    showMenu(open);
    if (open) nav.querySelector("a").focus({preventScroll: true});
  });
  document.addEventListener("click", e => {
    if (!menu.contains(e.target)) showMenu(false);
  });
  document.addEventListener("focusin", e => {
    if (!nav.contains(e.target) && e.target !== menu) showMenu(false);
  });
  document.addEventListener("keydown", e => {
    if (e.key === "Escape" && nav.classList.contains("open")) {
      showMenu(false);
      menu.focus();
    }
  });

  // Keep every purchase link usable without waiting for the optional second image.
  const scene = get(".scene");
  const controls = get(".switcher");
  const [wash, result] = controls.querySelectorAll("button");
  const status = get("#image-status");
  function setPhoto(clean) {
    scene.classList.toggle("clean", clean);
    wash.setAttribute("aria-pressed", String(!clean));
    result.setAttribute("aria-pressed", String(clean));
    status.textContent = clean ? "Voiture après lavage" : "Lavage à la mousse";
  }
  let requested = false;
  wash.addEventListener("click", () => {
    requested = false;
    setPhoto(false);
  });
  result.addEventListener("click", async () => {
    requested = true;
    if (result.hasAttribute("aria-busy")) return;
    if (!scene.querySelector(".brillance")) {
      result.setAttribute("aria-busy", "true");
      scene.append(get("#after").content.cloneNode(true));
      const img = scene.querySelector(".brillance img");
      try {
        await img.decode();
      } catch {
        scene.querySelector(".brillance").remove();
        status.textContent = "Image indisponible. Réessayez.";
        return;
      } finally {
        result.removeAttribute("aria-busy");
      }
    }
    if (requested) setPhoto(true);
  });
  controls.hidden = false;

  const dialog = get("#compare");
  const compare = get(".compare");
  if (dialog.showModal) {
    compare.hidden = false;
    compare.addEventListener("click", () => dialog.showModal());
    dialog.addEventListener("click", event => {
      if (event.target !== dialog) return;
      const box = dialog.getBoundingClientRect();
      if (event.clientX < box.left || event.clientX > box.right ||
          event.clientY < box.top || event.clientY > box.bottom) dialog.close();
    });
  }

  const form = get("#booking-form");
  const pack = get("#booking-pack");
  const zone = get("#booking-quartier");
  const other = get("#booking-other");
  const car = get("#booking-vehicle");
  function syncZone() {
    const custom = zone.value === "Autre";
    get("#other").hidden = !custom;
    other.disabled = !custom;
    other.required = custom;
    get("#zone-note").hidden = !(custom || zone.value === "Bouskoura");
    if (!custom) other.value = "";
  }
  zone.addEventListener("change", syncZone);
  window.addEventListener("pageshow", syncZone);
  syncZone();
  for (const input of [other, car]) {
    input.addEventListener("input", () => input.setCustomValidity(""));
  }
  form.addEventListener("submit", event => {
    event.preventDefault();
    const district = zone.value === "Autre" ? other : zone;
    for (const field of [district, car]) {
      if (!field.value.trim()) {
        field.setCustomValidity("Veuillez compléter ce champ.");
        field.reportValidity();
        return;
      }
    }
    const message = [
      "Bonjour Lavage Daba, je souhaite réserver un lavage à domicile.",
      pack.value,
      "Quartier : " + district.value.trim(),
      "Voiture : " + car.value.trim(),
      "Pouvez-vous confirmer le tarif et les disponibilités ?"
    ].join("\n");
    const name = pack.selectedOptions[0].dataset.name;
    track("booking_submit", "booking_form", name);
    track("whatsapp_click", "booking_form", name);
    const link = new URL(get(".actions a[data-cta]").href);
    link.searchParams.set("text", message);
    location.href = link.href;
  });
  form.hidden = false;

  if ("IntersectionObserver" in window) {
    const quick = get(".quick");
    const visible = new Set();
    const update = () => {
      quick.hidden = visible.size > 0 || Boolean(document.activeElement.closest("#booking-form"));
    };
    const observer = new IntersectionObserver(entries => {
      for (const entry of entries) {
        if (entry.isIntersecting) visible.add(entry.target);
        else visible.delete(entry.target);
      }
      update();
    });
    for (const section of document.querySelectorAll(".hero, #booking-form button, .foot-top")) observer.observe(section);
    form.addEventListener("focusin", update);
    form.addEventListener("focusout", () => requestAnimationFrame(update));
  }
})();
