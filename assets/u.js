// A trial edition's locked dial shows a QR code for /U/<FACE>/<WATCH ID>, in
// capitals (the QR code's compact alphanumeric mode has no small letters).
// No such page exists, so GitHub Pages serves the 404 page, which runs this:
// it sends the address on to the unlock page with the face and the watch ID
// filled in. /U/ alone goes to the unlock page.
(function () {
  "use strict";
  var p = location.pathname;
  var m = /^\/u\/([a-z0-9-]+)\/([0-9a-z]{8})\/?$/i.exec(p);
  if (m) {
    location.replace("/unlock/?face=" + m[1].toLowerCase() + "&w=" + m[2].toUpperCase());
  } else if (/^\/u\/?$/i.test(p)) {
    location.replace("/unlock/");
  }
})();
