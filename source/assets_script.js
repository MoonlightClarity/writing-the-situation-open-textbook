
(function () {
  "use strict";
  var DATA = JSON.parse(document.getElementById("wb-data").textContent);
  var BOOK = DATA.book || "wb";
  var STOP = ["about","above","after","again","against","because","been","before","being","below","between","could","does","doing","down","during","each","from","have","having","here","into","more","most","other","over","same","some","such","than","that","their","them","then","there","these","they","this","those","through","under","until","very","were","what","when","where","which","while","with","would","your","will","also","just","only","much","many"];

  function el(tag, cls, txt) {
    var e = document.createElement(tag);
    if (cls) { e.className = cls; }
    if (txt !== undefined && txt !== null) { e.textContent = txt; }
    return e;
  }
  function store(k) { try { return window.localStorage.getItem(k); } catch (e) { return null; } }
  function put(k, v) { try { window.localStorage.setItem(k, v); } catch (e) { } }
  function words(s) { var t = String(s || "").trim(); return t ? t.split(/\s+/).length : 0; }
  function key(slug, f) { return BOOK + "::" + slug + "::" + f; }
  function contentWords(s) {
    return String(s || "").toLowerCase().split(/[^a-z]+/).filter(function (w) {
      return w.length > 4 && STOP.indexOf(w) < 0;
    });
  }
  function norm(s) {
    return String(s || "").toLowerCase().replace(/[^a-z0-9 ]+/g, " ").replace(/\s+/g, " ").trim();
  }

  function fieldValues(slug) {
    var out = {};
    var raw = store(key(slug, "__values"));
    if (raw) { try { out = JSON.parse(raw); } catch (e) { out = {}; } }
    return out;
  }
  function saveValues(slug, obj) { put(key(slug, "__values"), JSON.stringify(obj)); }

  function setFb(scope, ok, msg) {
    var fb = scope.querySelector(".fb");
    if (!fb) { return; }
    fb.textContent = msg;
    fb.className = "fb " + (ok ? "ok" : "no");
  }

  function checkField(f, val, vals, checked) {
    var msgs = [], ok = true, c = f.check || {};
    if (f.kind === "number") {
      var n = parseFloat(val);
      if (!isFinite(n)) { return { ok: false, msg: "Enter a number." }; }
      if (c.minWords !== undefined && n < c.minWords) { ok = false; msgs.push("Enter at least " + c.minWords + "."); }
      if (c.maxWords !== undefined && n > c.maxWords) { ok = false; msgs.push("That is above the suggested maximum of " + c.maxWords + "."); }
      return { ok: ok, msg: ok ? "Recorded." : msgs.join(" ") };
    }
    if (f.kind === "checkbox-group") {
      var count = checked ? checked.length : 0;
      if (c.minChecks !== undefined && count < c.minChecks) { ok = false; msgs.push("Select at least " + c.minChecks + " (you selected " + count + ")."); }
      return { ok: ok, msg: ok ? "Recorded: " + count + " selected." : msgs.join(" ") };
    }
    var w = words(val);
    if (c.minWords !== undefined && w < c.minWords) { ok = false; msgs.push("Write at least " + c.minWords + " words (you have " + w + ")."); }
    if (c.maxWords !== undefined && w > c.maxWords) { ok = false; msgs.push("You are over the suggested maximum of " + c.maxWords + " words (" + w + ")."); }
    if (c.anyOfWords) {
      var low = String(val).toLowerCase(), found = false;
      for (var i = 0; i < c.anyOfWords.length; i++) { if (low.indexOf(String(c.anyOfWords[i]).toLowerCase()) >= 0) { found = true; } }
      if (!found) { ok = false; msgs.push("Include one of these: " + c.anyOfWords.join(", ") + "."); }
    }
    if (c.allOfWords) {
      for (var j = 0; j < c.allOfWords.length; j++) {
        if (low.indexOf(String(c.allOfWords[j]).toLowerCase()) < 0) { ok = false; msgs.push("This is missing: " + c.allOfWords[j] + "."); }
      }
    }
    if (c.requiresYear && !/(19|20)\d{2}/.test(String(val))) { ok = false; msgs.push("Include a year (19xx or 20xx)."); }
    if (c.overlapWith) {
      var other = vals[c.overlapWith.field] || "";
      var mine = contentWords(val), theirs = contentWords(other), shared = 0;
      for (var k = 0; k < mine.length; k++) { if (theirs.indexOf(mine[k]) >= 0) { shared = shared + 1; } }
      if (shared < (c.overlapWith.min || 1)) {
        ok = false;
        msgs.push("Your explanation should mention something specific that appears in your support.");
      }
    }
    return { ok: ok, msg: ok ? "Looks complete." : msgs.join(" ") };
  }

  function renderForm(wb, w) {
    var body = wb.querySelector(".wb-body");
    var vals = fieldValues(w.slug);
    var scope = el("div", "wb-form");
    var inputs = {};

    function refreshSum() {
      var box = scope.querySelector(".ledger-total");
      if (!box) { return; }
      var total = 0;
      var sum = w.sum || {};
      (sum.fields || []).forEach(function (fid) {
        var v = parseFloat(vals[fid]);
        if (isFinite(v)) { total = total + v; }
      });
      var gap = (sum.target || 0) - total;
      box.textContent = sum.label + ": " + total + " words" +
        (sum.target ? " (course target " + sum.target + "; " + (gap > 0 ? gap + " to go" : gap + " over target") + ")" : "");
    }

    (w.fields || []).forEach(function (f) {
      var row = el("div", "wb-field");
      var id = wb.id + "__" + f.id;
      var lab = el("label", null, f.label);
      lab.setAttribute("for", id);
      row.appendChild(lab);
      if (f.help) { row.appendChild(el("p", "help", f.help)); }
      var input;
      if (f.kind === "textarea") {
        input = el("textarea");
        input.rows = f.rows || 4;
      } else if (f.kind === "number") {
        input = el("input");
        input.type = "number";
        input.min = "0";
      } else if (f.kind === "checkbox-group") {
        input = el("div", "wb-checks");
      } else {
        input = el("input");
        input.type = "text";
      }
      input.id = id;
      inputs[f.id] = input;

      if (f.kind === "checkbox-group") {
        var chosen = String(vals[f.id] || "").split("|").filter(Boolean);
        (f.options || []).forEach(function (o) {
          var wrap = el("label", "opt");
          var cb = el("input");
          cb.type = "checkbox";
          cb.value = o.id;
          cb.checked = chosen.indexOf(o.id) >= 0;
          cb.addEventListener("change", function () {
            var now = [];
            input.querySelectorAll("input").forEach(function (c) { if (c.checked) { now.push(c.value); } });
            vals[f.id] = now.join("|");
            saveValues(w.slug, vals);
            refreshSum();
          });
          wrap.appendChild(cb);
          wrap.appendChild(document.createTextNode(o.label));
          input.appendChild(wrap);
        });
      } else {
        input.value = vals[f.id] || "";
        var count = el("span", "count");
        if (f.kind === "textarea") { row.appendChild(count); }
        input.addEventListener("input", function () {
          vals[f.id] = input.value;
          saveValues(w.slug, vals);
          if (f.kind === "textarea") { count.textContent = words(input.value) + " words"; }
          refreshSum();
        });
        if (f.kind === "textarea") { count.textContent = words(input.value) + " words"; }
      }
      row.appendChild(input);

      var row2 = el("div", "checkrow");
      var btn = el("button", "secondary", "Check");
      btn.type = "button";
      btn.addEventListener("click", function () {
        var checked = [];
        if (f.kind === "checkbox-group") {
          input.querySelectorAll("input").forEach(function (c) { if (c.checked) { checked.push(c.value); } });
        }
        var res = checkField(f, vals[f.id] || "", vals, checked);
        setFb(row2, res.ok, res.msg);
      });
      row2.appendChild(btn);
      row2.appendChild(el("span", "fb"));
      row.appendChild(row2);
      scope.appendChild(row);
    });

    if (w.sum) {
      var box = el("div", "ledger-total");
      scope.appendChild(box);
      refreshSum();
    }
    body.appendChild(scope);
  }

  function renderMC(wb, w) {
    var body = wb.querySelector(".wb-body");
    var vals = fieldValues(w.slug);
    (w.questions || []).forEach(function (q) {
      var fs = el("fieldset");
      var lg = el("legend", null, q.prompt);
      fs.appendChild(lg);
      var expl = el("div", "mc-explain");
      expl.style.display = "none";
      (q.options || []).forEach(function (o) {
        var wrap = el("label", "opt");
        var radio = el("input");
        radio.type = "radio";
        radio.name = wb.id + "__" + q.id;
        radio.value = o.id;
        radio.checked = vals[q.id] === o.id;
        radio.addEventListener("change", function () {
          vals[q.id] = o.id;
          saveValues(w.slug, vals);
          var right = o.id === q.answer;
          expl.textContent = (right ? "Correct. " : "Not quite. ") + (q.explanation || "");
          expl.className = "mc-explain " + (right ? "good" : "bad");
          expl.style.display = "block";
        });
        wrap.appendChild(radio);
        wrap.appendChild(document.createTextNode(o.text));
        fs.appendChild(wrap);
      });
      fs.appendChild(expl);
      body.appendChild(fs);
    });
  }

  function renderMatch(wb, w) {
    var body = wb.querySelector(".wb-body");
    var vals = fieldValues(w.slug);
    var scope = el("div");
    var right = w.right || [];
    (w.left || []).forEach(function (l, i) {
      var row = el("div", "wb-field");
      row.appendChild(el("p", null, l.text));
      var sel = el("select");
      sel.id = wb.id + "__" + l.id;
      sel.setAttribute("aria-label", "Match: " + l.text);
      var blank = el("option", null, "-- choose --");
      blank.value = "";
      sel.appendChild(blank);
      var shift = (i + 1) % right.length;
      for (var j = 0; j < right.length; j++) {
        var item = right[(j + shift) % right.length];
        var opt = el("option", null, item.text);
        opt.value = item.id;
        sel.appendChild(opt);
      }
      sel.value = vals[l.id] || "";
      sel.addEventListener("change", function () {
        vals[l.id] = sel.value;
        saveValues(w.slug, vals);
      });
      row.appendChild(sel);
      scope.appendChild(row);
    });
    var row2 = el("div", "checkrow");
    var btn = el("button", "secondary", "Check matches");
    btn.type = "button";
    var fb = el("span", "fb");
    btn.addEventListener("click", function () {
      var rightCount = 0, wrong = [];
      (w.left || []).forEach(function (l) {
        if (vals[l.id] && w.pairs[l.id] === vals[l.id]) { rightCount = rightCount + 1; }
        else if (vals[l.id]) { wrong.push(l.text); }
      });
      setFb(row2, rightCount === (w.left || []).length, rightCount + " of " + (w.left || []).length + " correct." + (wrong.length ? " Review: " + wrong.join("; ") : ""));
    });
    row2.appendChild(btn);
    row2.appendChild(fb);
    scope.appendChild(row2);
    body.appendChild(scope);
  }

  function renderCombine(wb, w) {
    var body = wb.querySelector(".wb-body");
    var vals = fieldValues(w.slug);
    (w.items || []).forEach(function (it) {
      var row = el("div", "wb-field");
      row.appendChild(el("p", null, it.sentences.join(" ")));
      var id = wb.id + "__" + it.id;
      var lab = el("label", null, "Your combination:");
      lab.setAttribute("for", id);
      row.appendChild(lab);
      var ta = el("textarea");
      ta.id = id;
      ta.rows = 3;
      ta.value = vals[it.id] || "";
      ta.addEventListener("input", function () { vals[it.id] = ta.value; saveValues(w.slug, vals); });
      row.appendChild(ta);
      var row2 = el("div", "checkrow");
      var btn = el("button", "secondary", "Compare with the model");
      btn.type = "button";
      var fb = el("span", "fb");
      btn.addEventListener("click", function () {
        var mine = norm(ta.value);
        var ok = (it.accepted || []).some(function (a) { return norm(a) === mine; });
        setFb(row2, ok, ok ? "Your sentence matches a model answer." : "Model: " + (it.accepted || [])[0] + " " + (it.explanation || ""));
      });
      row2.appendChild(btn);
      row2.appendChild(fb);
      row.appendChild(row2);
      body.appendChild(row);
    });
  }

  function renderAnnotate(wb, w) {
    var body = wb.querySelector(".wb-body");
    var vals = fieldValues(w.slug);
    var scope = el("div");
    var tagRow = el("div", "checkrow");
    var current = null;
    (w.tags || []).forEach(function (t) {
      var b = el("button", "secondary", t.label);
      b.type = "button";
      b.setAttribute("data-tag", t.id);
      b.addEventListener("click", function () {
        current = t.id;
        tagRow.querySelectorAll("button").forEach(function (x) { x.classList.remove("selected"); });
        b.classList.add("selected");
      });
      tagRow.appendChild(b);
    });
    scope.appendChild(tagRow);
    var passage = el("p");
    (w.segments || []).forEach(function (s) {
      var span = el("span", "seg");
      span.id = wb.id + "__" + s.id;
      span.setAttribute("role", "button");
      span.setAttribute("tabindex", "0");
      span.setAttribute("data-seg", s.id);
      span.textContent = s.text + " ";
      var tag = vals[s.id];
      if (tag) {
        span.classList.add("tagged");
        var found = (w.tags || []).filter(function (t) { return t.id === tag; })[0];
        span.appendChild(el("span", "tagname", found ? found.label : tag));
      }
      function apply() {
        if (!current) { return; }
        vals[s.id] = current;
        saveValues(w.slug, vals);
        span.classList.add("tagged");
        span.innerHTML = "";
        span.appendChild(document.createTextNode(s.text + " "));
        var f2 = (w.tags || []).filter(function (t) { return t.id === current; })[0];
        span.appendChild(el("span", "tagname", f2 ? f2.label : current));
      }
      span.addEventListener("click", apply);
      span.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); apply(); } });
      passage.appendChild(span);
    });
    scope.appendChild(passage);
    var row2 = el("div", "checkrow");
    var btn = el("button", "secondary", "Check labels");
    btn.type = "button";
    var fb = el("span", "fb");
    btn.addEventListener("click", function () {
      var right = 0, missing = [];
      (w.segments || []).forEach(function (s) {
        if (vals[s.id] && w.key[s.id] === vals[s.id]) { right = right + 1; }
        else { missing.push(s.text.slice(0, 34) + "..."); }
      });
      setFb(row2, right === (w.segments || []).length, right + " of " + (w.segments || []).length + " correct." + (missing.length ? " Review: " + missing.join(" | ") : "") + " " + (w.explanation || ""));
    });
    row2.appendChild(btn);
    row2.appendChild(fb);
    scope.appendChild(row2);
    body.appendChild(scope);
  }

  function renderScorer(wb, w) {
    var body = wb.querySelector(".wb-body");
    var vals = fieldValues(w.slug);
    var scope = el("div");
    var out = el("div", "ledger-total");
    scope.appendChild(out);
    var maxLevel = w.maxLevel || 4;

    function compute() {
      var num = 0, den = 0, best = null, bestGain = 0;
      (w.criteria || []).forEach(function (c) {
        var level = parseInt(vals[c.id], 10);
        if (!isFinite(level)) { level = 0; }
        den = den + c.weight * maxLevel;
        num = num + level * c.weight;
        var gain = c.weight * (maxLevel - level);
        if (level > 0 && gain > bestGain) { bestGain = gain; best = c; }
      });
      var pct = den > 0 ? (num / den) * 100 : 0;
      var msg = "Score: " + pct.toFixed(1) + " out of 100 (sum of level x weight = " + num + "; sum of weight x max level = " + den + ").";
      if (best) {
        msg += " Highest-leverage revision target: " + best.name + " - one level there adds " + bestGain + " points.";
      } else if (den > 0) {
        msg += " Score every criterion to see your highest-leverage revision target.";
      }
      out.textContent = msg;
    }

    (w.criteria || []).forEach(function (c) {
      var fs = el("fieldset");
      fs.appendChild(el("legend", null, c.name + " (weight " + c.weight + ")"));
      for (var lv = maxLevel; lv >= 1; lv--) {
        let level = lv;
        var wrap = el("label", "opt");
        var radio = el("input");
        radio.type = "radio";
        radio.name = wb.id + "__" + c.id;
        radio.value = String(level);
        radio.checked = vals[c.id] === String(level);
        radio.addEventListener("change", function () {
          vals[c.id] = String(level);
          saveValues(w.slug, vals);
          compute();
        });
        wrap.appendChild(radio);
        wrap.appendChild(document.createTextNode(lv + " - " + (c.levels[String(lv)] || "")));
        fs.appendChild(wrap);
      }
      scope.appendChild(fs);
    });
    var row = el("div", "checkrow");
    var btn = el("button", "secondary", "Recalculate");
    btn.type = "button";
    btn.addEventListener("click", compute);
    row.appendChild(btn);
    scope.appendChild(row);
    body.appendChild(scope);
    compute();
  }

  function renderChecklist(wb, w) {
    var body = wb.querySelector(".wb-body");
    var vals = fieldValues(w.slug);
    var scope = el("div");
    var summary = el("div", "ledger-total");
    scope.appendChild(summary);

    function compute() {
      var rows = [];
      (w.items || []).forEach(function (it) {
        var s = parseInt(vals[it.id + "_sev"], 10) || 0;
        var f = parseInt(vals[it.id + "_freq"], 10) || 0;
        rows.push({ it: it, s: s, f: f, p: s * f });
      });
      rows.sort(function (a, b) { return b.p - a.p; });
      var lines = rows.map(function (r, i) {
        return (i + 1) + ". " + r.it.label + " (priority " + r.p + ")";
      });
      summary.textContent = "Priority order (severity x frequency):\n" + lines.join("\n");
    }

    (w.items || []).forEach(function (it) {
      var row = el("div", "wb-field");
      row.appendChild(el("p", null, it.label));
      if (it.detail) { row.appendChild(el("p", "help", it.detail)); }
      var line = el("div", "checkrow");
      var sSel = el("select");
      sSel.setAttribute("aria-label", "Severity for " + it.label);
      var fSel = el("select");
      fSel.setAttribute("aria-label", "Frequency for " + it.label);
      [["", "-- severity --"], ["1", "1 - minor"], ["2", "2 - moderate"], ["3", "3 - major"]].forEach(function (o) {
        var op = el("option", null, o[1]); op.value = o[0]; sSel.appendChild(op);
      });
      [["", "-- frequency --"], ["1", "1 - once"], ["2", "2 - in several places"], ["3", "3 - throughout"]].forEach(function (o) {
        var op = el("option", null, o[1]); op.value = o[0]; fSel.appendChild(op);
      });
      sSel.value = vals[it.id + "_sev"] || "";
      fSel.value = vals[it.id + "_freq"] || "";
      function sync() {
        vals[it.id + "_sev"] = sSel.value;
        vals[it.id + "_freq"] = fSel.value;
        saveValues(w.slug, vals);
        compute();
      }
      sSel.addEventListener("change", sync);
      fSel.addEventListener("change", sync);
      line.appendChild(el("span", null, "Severity"));
      line.appendChild(sSel);
      line.appendChild(el("span", null, "Frequency"));
      line.appendChild(fSel);
      row.appendChild(line);
      scope.appendChild(row);
    });
    body.appendChild(scope);
    compute();
  }

  function hashSeed(s) {
    var h = 2166136261;
    for (var i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = (h * 16777619) >>> 0; }
    return h >>> 0;
  }
  function rng(seed) {
    var a = seed >>> 0;
    return function () {
      a = (a + 0x6D2B79F5) >>> 0;
      var t = a;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  function renderPrompts(wb, w) {
    var body = wb.querySelector(".wb-body");
    var vals = fieldValues(w.slug);
    var scope = el("div");
    var row = el("div", "checkrow");
    var lab = el("label", null, "Seed:");
    lab.setAttribute("for", wb.id + "__seed");
    var seed = el("input");
    seed.type = "text";
    seed.id = wb.id + "__seed";
    seed.value = vals.seed || w.seed || "rookery";
    row.appendChild(lab);
    row.appendChild(seed);
    var gen = el("button", "secondary", "Generate questions");
    gen.type = "button";
    row.appendChild(gen);
    scope.appendChild(row);
    var out = el("ol");
    scope.appendChild(out);
    var ta = el("textarea");
    ta.rows = 6;
    ta.id = wb.id + "__answers";
    ta.value = vals.answers || "";
    ta.setAttribute("aria-label", "Your answers to three of the generated questions");
    var cLab = el("label", null, "Your answers to three of the questions:");
    cLab.setAttribute("for", ta.id);
    scope.appendChild(cLab);
    scope.appendChild(ta);
    ta.addEventListener("input", function () { vals.answers = ta.value; saveValues(w.slug, vals); });
    seed.addEventListener("input", function () { vals.seed = seed.value; saveValues(w.slug, vals); });

    function generate() {
      vals.seed = seed.value;
      saveValues(w.slug, vals);
      var rand = rng(hashSeed(String(seed.value || "rookery")));
      var pools = w.pools || {};
      var qPool = pools.question || ["What is the reader's problem?"];
      var used = {}, list = [];
      var count = w.count || 6;
      var guard = 0;
      while (list.length < count && guard < 500) {
        guard = guard + 1;
        var idx = Math.floor(rand() * qPool.length);
        if (used[idx]) { continue; }
        used[idx] = true;
        var lens = pools.lens || ["argument"];
        var srcs = pools.sources || ["your own material"];
        var lensPick = lens[Math.floor(rand() * lens.length)];
        var srcPick = srcs[Math.floor(rand() * srcs.length)];
        list.push(qPool[idx] + "  [" + lensPick + " lens; use " + srcPick + "]");
      }
      out.innerHTML = "";
      list.forEach(function (t) { out.appendChild(el("li", null, t)); });
    }
    gen.addEventListener("click", generate);
    body.appendChild(scope);
    generate();
  }

  function renderWidget(wb) {
    var slug = wb.getAttribute("data-slug");
    var w = DATA.widgets[slug];
    var body = wb.querySelector(".wb-body");
    if (!body) { return; }
    if (!w) {
      body.appendChild(el("p", null, "This activity could not be loaded."));
      return;
    }
    var title = wb.querySelector(".wb-title");
    if (title && w.title) { title.textContent = w.title; }
    var instr = wb.querySelector(".wb-instructions");
    if (instr && w.instructions && !instr.textContent.trim()) { instr.textContent = w.instructions; }
    if (w.type === "form") { renderForm(wb, w); }
    else if (w.type === "mc") { renderMC(wb, w); }
    else if (w.type === "match") { renderMatch(wb, w); }
    else if (w.type === "combine") { renderCombine(wb, w); }
    else if (w.type === "annotate") { renderAnnotate(wb, w); }
    else if (w.type === "scorer") { renderScorer(wb, w); }
    else if (w.type === "checklist") { renderChecklist(wb, w); }
    else if (w.type === "prompts") { renderPrompts(wb, w); }
  }

  function exportSection(sectionId) {
    var section = document.getElementById(sectionId);
    if (!section) { return; }
    var lines = [];
    var h = section.querySelector("h2");
    lines.push("# " + (h ? h.textContent : sectionId));
    lines.push("");
    section.querySelectorAll(".wb").forEach(function (wb) {
      var slug = wb.getAttribute("data-slug");
      var title = wb.querySelector(".wb-title");
      lines.push("## " + (title ? title.textContent : slug));
      lines.push("");
      var vals = fieldValues(slug);
      Object.keys(vals).forEach(function (f) {
        if (f === "seed" || f === "answers" || f.indexOf("_sev") > -1 || f.indexOf("_freq") > -1) { return; }
        var v = vals[f];
        if (!v) { return; }
        var label = f;
        var lab = wb.querySelector("label[for$='__" + f + "']");
        if (lab) { label = lab.textContent; }
        lines.push("**" + label + "**");
        lines.push("");
        lines.push(String(v));
        lines.push("");
      });
      var qs = section.querySelectorAll(".wb-body fieldset");
      lines.push("");
    });
    var blob = new Blob([lines.join("\n")], { type: "text/markdown;charset=utf-8" });
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url;
    a.download = sectionId + "-student-work.md";
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    setTimeout(function () { URL.revokeObjectURL(url); }, 2000);
  }

  function jumpTo(target) {
    var top = window.pageYOffset + target.getBoundingClientRect().top;
    try {
      window.scrollTo({ top: top, left: 0, behavior: "instant" });
    } catch (e) {
      window.scrollTo(0, top);
    }
  }

  function initSearch() {
    var input = document.getElementById("book-search");
    var results = document.getElementById("search-results");
    if (!input || !results) { return; }
    input.addEventListener("input", function () {
      var q = input.value.trim().toLowerCase();
      results.innerHTML = "";
      if (q.length < 2) { return; }
      var hits = [];
      (DATA.search || []).forEach(function (item) {
        var hay = (item.t + " " + item.s + " " + item.x).toLowerCase();
        if (hay.indexOf(q) >= 0) { hits.push(item); }
      });
      if (!hits.length) {
        results.appendChild(el("p", null, "No match. Try a term such as thesis, paragraph, comma splice, or MLA."));
        return;
      }
      var list = el("ol");
      hits.slice(0, 12).forEach(function (item) {
        var li = el("li");
        var a = el("a", null, item.t);
        a.href = "#" + item.a;
        li.appendChild(a);
        li.appendChild(el("span", "snip", item.s + " - " + item.x));
        list.appendChild(li);
      });
      results.appendChild(list);
    });
  }

  function init() {
    document.querySelectorAll(".wb").forEach(renderWidget);
    document.querySelectorAll("[data-export-section]").forEach(function (b) {
      b.addEventListener("click", function () { exportSection(b.getAttribute("data-export-section")); });
    });
    document.querySelectorAll("[data-print]").forEach(function (b) {
      b.addEventListener("click", function () { window.print(); });
    });
    document.querySelectorAll("[data-goto]").forEach(function (a) {
      a.addEventListener("click", function (e) {
        var t = document.querySelector(a.getAttribute("data-goto"));
        if (t) { e.preventDefault(); jumpTo(t); }
      });
    });
    document.addEventListener("click", function (e) {
      var a = e.target && e.target.closest ? e.target.closest('a[href^="#"]') : null;
      if (!a || a.hasAttribute("data-goto")) { return; }
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) { return; }
      if (e.button && e.button !== 0) { return; }
      var href = a.getAttribute("href");
      if (!href || href === "#") { return; }
      var t = null;
      try { t = document.querySelector(href); } catch (err) { return; }
      if (!t) { return; }
      e.preventDefault();
      jumpTo(t);
      if (window.history && window.history.pushState) {
        window.history.pushState(null, "", href);
      } else {
        window.location.hash = href;
      }
    });
    initSearch();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
