// A trial edition's locked dial shows a QR code for /U/<FACE>/<WATCH ID>, in
// capitals (the QR code's compact alphanumeric mode has no small letters).
// No such page exists, so GitHub Pages serves the 404 page, which runs this:
// it sends the address on to the unlock page with the face and the watch ID
// filled in. /U/ alone goes to the unlock page. Either way the unlock page is
// the one in the phone's language, where the site has it (the page's
// glean-unlock-langs, written by build.py), else the English one.
(function () {
  "use strict";
  var meta = document.querySelector('meta[name="glean-unlock-langs"]');
  var have = ((meta && meta.getAttribute("content")) || "en").split(" ");
  // A browser language as the site's code: zh-Hans-CN and zh-SG read
  // Simplified Chinese, zh-Hant, zh-HK and zh-MO Traditional; in is
  // Indonesian's old code.
  function code(tag) {
    var t = String(tag || "").toLowerCase();
    if (/^zh-(hant|tw|hk|mo)/.test(t)) return "zh-tw";
    if (/^zh/.test(t)) return "zh-cn";
    if (/^in(-|$)/.test(t)) return "id";
    return t.split("-")[0];
  }
  function page() {
    var asked = navigator.languages && navigator.languages.length ? navigator.languages
      : [navigator.language];
    for (var i = 0; i < asked.length; i++) {
      var c = code(asked[i]);
      if (c === "en") break;
      if (have.indexOf(c) >= 0) return "/" + c + "/unlock/";
    }
    return "/unlock/";
  }
  var p = location.pathname;
  var m = /^\/u\/([a-z0-9-]+)\/([0-9a-z]{8})\/?$/i.exec(p);
  if (m) {
    location.replace(page() + "?face=" + m[1].toLowerCase() + "&w=" + m[2].toUpperCase());
  } else if (/^\/u\/?$/i.test(p)) {
    location.replace(page());
  }
})();
