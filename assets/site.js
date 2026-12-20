// Lesson progress (saved in this browser only) and mobile sidebar toggle.
(function () {
  const KEY = "smai-done";
  const load = () => { try { return JSON.parse(localStorage.getItem(KEY)) || []; } catch (e) { return []; } };
  const save = d => { try { localStorage.setItem(KEY, JSON.stringify(d)); } catch (e) {} };

  function paint() {
    const done = load();
    document.querySelectorAll("[data-lesson]").forEach(el =>
      el.classList.toggle("done", done.includes(el.dataset.lesson)));
    const btn = document.getElementById("mark-done");
    if (btn) {
      const is = done.includes(btn.dataset.slug);
      btn.classList.toggle("is-done", is);
      btn.textContent = is ? "✓ Completed" : "Mark lesson as complete";
    }
    const count = document.getElementById("done-count");
    if (count) count.textContent = done.length;
  }

  const btn = document.getElementById("mark-done");
  if (btn) btn.addEventListener("click", () => {
    let d = load(); const s = btn.dataset.slug;
    d = d.includes(s) ? d.filter(x => x !== s) : d.concat(s);
    save(d); paint();
  });

  const toggle = document.querySelector(".sidebar-toggle");
  if (toggle) toggle.addEventListener("click", () =>
    document.querySelector(".sidebar").classList.toggle("open"));

  paint();
})();
