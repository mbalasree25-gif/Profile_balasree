(() => {
  "use strict";
  const yr = new Date().getFullYear();
  document.querySelectorAll("#year,.yr").forEach(e => (e.textContent = yr));

  // mobile menu
  const nav = document.querySelector(".nav"), burger = document.querySelector(".burger"), menu = document.getElementById("menu");
  const setMenu = open => { menu.classList.toggle("open", open); nav.classList.toggle("open", open); burger.setAttribute("aria-expanded", open); };
  burger.addEventListener("click", () => setMenu(!menu.classList.contains("open")));
  menu.addEventListener("click", e => { if (e.target.tagName === "A") setMenu(false); });

  // reveal on scroll
  const items = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { threshold: 0.12 });
    items.forEach(el => io.observe(el));
  } else items.forEach(el => el.classList.add("in"));

  // contact form (AJAX, falls back to normal POST without JS)
  const form = document.getElementById("contact-form"), status = document.getElementById("form-status");
  form.addEventListener("submit", async e => {
    e.preventDefault();
    const btn = form.querySelector("button");
    btn.disabled = true; status.className = ""; status.textContent = "Sending…";
    try {
      const res = await fetch(form.action, { method: "POST", body: new FormData(form), headers: { "X-Requested-With": "XMLHttpRequest" } });
      const data = await res.json();
      if (data.ok) { form.reset(); status.className = "ok"; status.textContent = "Thanks! Your message has been sent."; }
      else { status.className = "err"; status.textContent = Object.values(data.errors)[0] || "Please check the form."; }
    } catch { status.className = "err"; status.textContent = "Network error. Please try again."; }
    btn.disabled = false;
  });
})();
