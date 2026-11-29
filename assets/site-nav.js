(() => {
  const links = [
    ["index.html", "Accueil"],
    ["vision.html", "Vision"],
    ["memoire.html", "Mémoire"],
    ["parcours.html", "Parcours"],
    ["fonctionnement.html", "Le projet"],
    ["ethique.html", "Valeurs"]
  ];
  const current = location.pathname.split("/").pop() || "index.html";
  const host = document.getElementById("site-navigation");
  if (!host) return;

  const header = document.createElement("header");
  header.className = "site-header";
  const brand = document.createElement("a");
  brand.className = "brand";
  brand.href = "index.html";
  brand.setAttribute("aria-label", "Cosmic Life Continuum, accueil");
  brand.innerHTML = '<span class="brand-mark">CLC</span><span class="brand-name">Cosmic Life Continuum<small>Exploration, connaissance et continuité.</small></span>';

  const nav = document.createElement("nav");
  nav.className = "site-nav";
  nav.setAttribute("aria-label", "Navigation principale");
  links.forEach(([href, label]) => {
    const link = document.createElement("a");
    link.href = href;
    link.textContent = label;
    if (href === current) link.setAttribute("aria-current", "page");
    nav.appendChild(link);
  });

  header.append(brand, nav);
  host.replaceWith(header);
})();