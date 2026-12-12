// The unlock page: checks a watch ID with the key server, opens Paddle's
// checkout for that face and watch, and shows the code once the sale is in.
// Its settings are the form's data- attributes, written by build.py.
(function () {
  "use strict";
  var form = document.getElementById("unlock");
  if (!form) return;
  var server = form.getAttribute("data-server");
  var token = form.getAttribute("data-token");
  var env = form.getAttribute("data-env");
  var face = document.getElementById("unlock-face");
  var watch = document.getElementById("unlock-watch");
  var go = document.getElementById("unlock-go");
  var status = document.getElementById("unlock-status");
  var box = document.getElementById("unlock-code");
  var theCode = document.getElementById("unlock-the-code");
  var pick = document.getElementById("unlock-pick");
  var pickImg = document.getElementById("unlock-pick-img");
  var pickName = document.getElementById("unlock-pick-name");
  var pickSub = document.getElementById("unlock-pick-sub");
  var ID = /^[0-9A-HJKMNP-TV-Z]{8}$/;

  // The face chosen, as its <option>, or null while none is: the menu starts
  // on "Choose your face", which can never be bought.
  function chosen() {
    var opt = face.options[face.selectedIndex];
    return opt && opt.value && opt.getAttribute("data-price") ? opt : null;
  }
  function option(slug) {
    for (var i = 0; i < face.options.length; i++) {
      if (face.options[i].value === slug) return face.options[i];
    }
    return null;
  }
  function nameOf(opt) { return opt.textContent.split(" · ")[0]; }

  // The chosen face's picture and name beside the menu, to check by eye.
  function showPick() {
    var opt = chosen();
    if (!opt) { pick.hidden = true; return; }
    pickImg.src = opt.getAttribute("data-img");
    pickImg.alt = nameOf(opt) + " on a watch";
    pickName.textContent = nameOf(opt);
    pickSub.textContent = opt.getAttribute("data-sub") || "";
    pick.hidden = false;
  }
  function choose(slug) {
    var opt = option(slug);
    if (opt) face.selectedIndex = opt.index;
    showPick();
  }

  // A face's page links here as /unlock/?face=<slug>: that face is chosen.
  var asked = (/[?&]face=([a-z0-9-]+)/.exec(location.search) || [])[1];
  if (asked) choose(asked); else showPick(); // a menu the browser restored
  // A trial's QR code comes here (through /U/<face>/<id> and the 404 page)
  // as ?face=<slug>&w=<watch id>: the ID is filled in too, nothing to type.
  var given = normalize((/[?&]w=([0-9A-Za-z-]+)/.exec(location.search) || [])[1]);
  if (/^[0-9A-HJKMNP-TV-Z]{8}$/.test(given)) {
    watch.value = pretty(given);
    if (chosen()) say(m("filled"));
  }
  face.addEventListener("change", function () {
    showPick();
    box.hidden = true;
    say("");
  });
  var confirmed = ""; // a face|watch the buyer says is right though the server never saw it
  var ready = false;

  // As the watch reads what people type: capitals, no spaces or dashes,
  // I and L as 1, O as 0.
  function normalize(s) {
    return String(s || "").toUpperCase().replace(/[^A-Z0-9]/g, "")
      .replace(/[IL]/g, "1").replace(/O/g, "0");
  }
  function pretty(s) { return s.slice(0, 4) + "-" + s.slice(4); }
  function say(text) { status.textContent = text; }
  // The page's messages are in its language, as the form's data-m-*
  // attributes (build.py): {face} and {to} are faces' names.
  function m(key, names) {
    var s = form.getAttribute("data-m-" + key) || "";
    for (var k in names || {}) s = s.split("{" + k + "}").join(names[k]);
    return s;
  }
  function busy(on) { go.disabled = on; }

  function showCode(c) {
    theCode.textContent = c;
    box.hidden = false;
    say("");
  }

  function ask(slug, id) {
    var url = server + "/watch?f=" + encodeURIComponent(slug) + "&w=" + encodeURIComponent(id);
    return fetch(url, { cache: "no-store" }).then(function (r) {
      if (!r.ok) throw new Error("server " + r.status);
      return r.json();
    });
  }

  if (window.Paddle) {
    try {
      if (env === "sandbox") window.Paddle.Environment.set("sandbox");
      window.Paddle.Initialize({ token: token, eventCallback: onPaddle });
      ready = true;
    } catch (e) { ready = false; }
  }

  // Prices in the visitor's currency: Paddle tells their country by IP and
  // gives each price as its checkout will, before tax. The page keeps its
  // US$ when Paddle answers in dollars or not at all.
  function localPrices() {
    var ids = [], seen = {};
    for (var i = 0; i < face.options.length; i++) {
      var p = face.options[i].getAttribute("data-price");
      if (p && !seen[p]) { seen[p] = true; ids.push(p); }
    }
    if (!ids.length || !window.Paddle.PricePreview) return;
    window.Paddle.PricePreview({
      items: ids.map(function (p) { return { priceId: p, quantity: 1 }; })
    }).then(function (r) {
      var d = r && r.data;
      if (!d || !d.currencyCode || d.currencyCode === "USD") return;
      var local = {};
      ((d.details && d.details.lineItems) || []).forEach(function (li) {
        var id = (li.price && li.price.id) || li.priceId;
        var shown = li.formattedTotals && li.formattedTotals.subtotal;
        if (id && shown) local[id] = (form.getAttribute("data-tax") || "{price}").split("{price}").join(shown);
      });
      for (var i = 0; i < face.options.length; i++) {
        var o = face.options[i], at = local[o.getAttribute("data-price")];
        if (at) o.textContent = nameOf(o) + " · " + at;
      }
      var tiles = document.querySelectorAll(".price-list .pp[data-price]");
      for (var j = 0; j < tiles.length; j++) {
        var t = local[tiles[j].getAttribute("data-price")];
        if (t) tiles[j].textContent = t;
      }
    }, function () { /* the US$ prices stay */ });
  }
  if (ready) localPrices();

  var pending = null; // {slug, id} of the open checkout
  function onPaddle(ev) {
    if (!ev || ev.name !== "checkout.completed" || !pending) return;
    var p = pending;
    pending = null;
    try { window.Paddle.Checkout.close(); } catch (e) { /* already closed */ }
    say(m("received"));
    var tries = 0;
    (function poll() {
      ask(p.slug, p.id).then(function (w) {
        if (w.code) { showCode(w.code); busy(false); return; }
        // Pix, UPI and MB WAY confirm a few minutes after the checkout
        // closes; the code is made only once Paddle has the money.
        if (++tries === 15) say(m("waiting"));
        if (tries < 200) { setTimeout(poll, 3000); return; }
        say(m("late"));
        busy(false);
      }, function () {
        if (++tries < 200) { setTimeout(poll, 3000); return; }
        say(m("offline"));
        busy(false);
      });
    })();
  }

  function checkout(slug, id) {
    var opt = chosen();
    if (!opt || opt.value !== slug) { // never a sale for a face not chosen
      say(m("choose"));
      busy(false);
      return;
    }
    if (!ready) {
      say(m("noload"));
      busy(false);
      return;
    }
    pending = { slug: slug, id: id };
    say("");
    window.Paddle.Checkout.open({
      items: [{ priceId: opt.getAttribute("data-price"), quantity: 1 }],
      customData: { face: slug, watch: id },
      settings: { displayMode: "overlay", allowLogout: true }
    });
    busy(false);
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    box.hidden = true;
    var opt = chosen();
    if (!opt) {
      say(m("choose"));
      face.focus();
      return;
    }
    var slug = opt.value;
    var id = normalize(watch.value);
    if (!ID.test(id)) {
      say(m("badid"));
      watch.focus();
      return;
    }
    watch.value = pretty(id);
    busy(true);
    say(m("checking"));
    ask(slug, id).then(function (w) {
      if (w.code) {
        say("");
        showCode(w.code);
        busy(false);
        return;
      }
      // Each face's trial shows its own watch ID: one that another face's
      // trial checked in with is that face's. Switch to it, never sell this
      // one (a Siffra ID was once paid for as Glob).
      var other = (w.elsewhere || []).filter(function (s) { return s !== slug; });
      if (!w.seen && other.length) {
        var to = option(other[0]);
        if (to && to.getAttribute("data-price")) {
          choose(other[0]);
          say(m("switched", { to: nameOf(to), face: nameOf(opt) }));
        } else {
          say(m("elsewhere", { face: nameOf(opt) }));
        }
        busy(false);
        return;
      }
      if (!w.seen && confirmed !== slug + "|" + id) {
        confirmed = slug + "|" + id;
        say(m("unseen", { face: nameOf(opt) }));
        busy(false);
        return;
      }
      checkout(slug, id);
    }, function () {
      say(m("down"));
      busy(false);
    });
  });
})();
