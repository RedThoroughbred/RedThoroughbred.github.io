/* Copy for AI, shared by the app sites on this domain (RedSynth Pad, WattBench).
   [data-copy-ai] copies the page's Markdown twin: the bar's data-md, a file on this same
   site made by tools/build-ai-docs.py. If the clipboard says no, the Markdown opens instead.
   [data-copy-text] copies the prompt in the nearest .prompt box (the ideas pages).
   .idea-filter [data-filter] chips show one category of ideas.
   No cookies, no storage, no requests beyond this site's own files. */
(function () {
  "use strict";
  function flash(btn, text) {
    var was = btn.getAttribute("data-label") || btn.textContent;
    btn.setAttribute("data-label", was);
    btn.textContent = text;
    btn.classList.add("done");
    setTimeout(function () { btn.textContent = was; btn.classList.remove("done"); }, 1800);
  }
  document.querySelectorAll("[data-copy-ai]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var bar = btn.closest("[data-md]");
      var url = bar && bar.getAttribute("data-md");
      if (!url) return;
      var open = function () { location.href = url; };
      var text = fetch(url).then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); });
      var copied;
      try {
        if (window.ClipboardItem && navigator.clipboard && navigator.clipboard.write) {
          // Safari wants the write started inside the tap, with the text still on its way.
          copied = navigator.clipboard.write([new ClipboardItem({
            "text/plain": text.then(function (t) { return new Blob([t], { type: "text/plain" }); })
          })]);
        } else if (navigator.clipboard && navigator.clipboard.writeText) {
          copied = text.then(function (t) { return navigator.clipboard.writeText(t); });
        }
      } catch (e) { copied = null; }
      if (!copied) { open(); return; }
      copied.then(function () { flash(btn, "Copied. Paste it into your AI"); }, open);
    });
  });
  document.querySelectorAll("[data-copy-text]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var box = btn.closest(".prompt");
      var pre = box && box.querySelector("pre");
      if (!pre || !navigator.clipboard) return;
      navigator.clipboard.writeText(pre.innerText.trim()).then(function () { flash(btn, "Copied"); });
    });
  });
  var chips = document.querySelectorAll(".idea-filter [data-filter]");
  chips.forEach(function (chip) {
    chip.addEventListener("click", function () {
      var f = chip.getAttribute("data-filter");
      chips.forEach(function (c) { c.setAttribute("aria-pressed", c === chip ? "true" : "false"); });
      document.querySelectorAll(".ideas-cat[data-cat], .ideas [data-cat]").forEach(function (el) {
        el.hidden = !(f === "all" || el.getAttribute("data-cat") === f);
      });
    });
  });
})();
