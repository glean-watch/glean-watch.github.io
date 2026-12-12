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
    if (chosen()) say("Your face and watch ID are filled in from the watch. Check the picture, then continue.");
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
        if (id && shown) local[id] = shown + " + tax";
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
    say("Payment received. Fetching your code…");
    var tries = 0;
    (function poll() {
      ask(p.slug, p.id).then(function (w) {
        if (w.code) { showCode(w.code); busy(false); return; }
        // Pix, UPI and MB WAY confirm a few minutes after the checkout
        // closes; the code is made only once Paddle has the money.
        if (++tries === 15) say("Waiting for your bank or wallet to confirm the payment. With some ways to pay this takes a few minutes; keep this page open.");
        if (tries < 200) { setTimeout(poll, 3000); return; }
        say("Your payment went through, but the code is not ready yet. Type the watch ID again in a few minutes to see it.");
        busy(false);
      }, function () {
        if (++tries < 200) { setTimeout(poll, 3000); return; }
        say("Your payment went through, but this page could not reach the server. Type the watch ID again later to see your code.");
        busy(false);
      });
    })();
  }

  function checkout(slug, id) {
    var opt = chosen();
    if (!opt || opt.value !== slug) { // never a sale for a face not chosen
      say("Choose your face first.");
      busy(false);
      return;
    }
    if (!ready) {
      say("The checkout could not load. Check that nothing blocks cdn.paddle.com, then reload the page.");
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
      say("Choose your face first: the one whose trial is on your watch.");
      face.focus();
      return;
    }
    var slug = opt.value;
    var id = normalize(watch.value);
    if (!ID.test(id)) {
      say("A watch ID is eight letters and digits, like K7Q2-9MXA. Check it against the face's settings.");
      watch.focus();
      return;
    }
    watch.value = pretty(id);
    busy(true);
    say("Checking the watch ID…");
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
          say("This watch ID comes from " + nameOf(to) + "'s trial, not " + nameOf(opt)
            + "'s, so we chose " + nameOf(to) + " for you. Check the picture, then press the button again.");
        } else {
          say("This watch ID comes from the trial of another face, not " + nameOf(opt)
            + ". Check which face is on your watch.");
        }
        busy(false);
        return;
      }
      if (!w.seen && confirmed !== slug + "|" + id) {
        confirmed = slug + "|" + id;
        say("This watch has not checked in with " + nameOf(opt) + "'s trial yet. Check that "
          + nameOf(opt) + " is the face on your watch, compare the ID with the one under Watch ID in its settings, and let the watch sync with your phone. If both are right, press the button again to pay.");
        busy(false);
        return;
      }
      checkout(slug, id);
    }, function () {
      say("The unlock server could not be reached. Try again in a minute.");
      busy(false);
    });
  });
})();
