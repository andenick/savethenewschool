(() => {
  const openedForPrint = new Set();
  function prepare() {
    for (const note of document.querySelectorAll("details.deal-notes:not([open])")) {
      openedForPrint.add(note);
      note.open = true;
    }
  }
  function restore() {
    for (const note of openedForPrint) note.open = false;
    openedForPrint.clear();
  }
  window.addEventListener("beforeprint", prepare);
  window.addEventListener("afterprint", restore);
  const media = window.matchMedia("print");
  media.addEventListener("change", event => event.matches ? prepare() : restore());
  if (media.matches) prepare();
})();
