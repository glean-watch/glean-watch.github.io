// The header's language menu is a <details>: it opens and closes on its own
// button with no script at all. This closes it as any menu closes, on a
// click or tap anywhere else on the page, or on Escape, which hands the
// focus back to the button.
(function () {
  "use strict";
  var menu = document.querySelector("details.lang");
  if (!menu) {
    return;
  }
  document.addEventListener("click", function (e) {
    if (menu.open && !menu.contains(e.target)) {
      menu.open = false;
    }
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && menu.open) {
      menu.open = false;
      menu.querySelector("summary").focus();
    }
  });
})();
