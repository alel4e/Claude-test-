// Runs the drill's own scheduling code (the CORE block of the built page) and checks the numbers.
// Usage: node tests/sim.js dist/mn3-drill.html
const fs = require("fs");
const html = fs.readFileSync(process.argv[2] || "dist/mn3-drill.html", "utf8");
const exam = html.match(/const EXAM = (\{.*?\});<\/script>/s)[1].replace(/<\\\//g, "</");
const core = html.split("// ======================= CORE-START")[1].split("// ======================= CORE-END")[0];
const api = new Function("EXAM_JSON", `const EXAM = JSON.parse(EXAM_JSON);\n//${core}\nreturn {EXAM, setRng, newState, status, wrongStreak, hiROI, isStar, buildLimited, buildPretest, buildTimed, buildLastPass, makePerm, notePerm, grade, record, poolIds, unitLevels, levelName, isReady, lastE, mergeStates, nextEndless, sequence};`)(exam);
const { EXAM } = api;
let seed = 12345; api.setRng(() => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648; });
const rnd = () => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648; };
const U = EXAM.units, ALL = U.map((_, k) => k);
const out = []; const log = s => { out.push(s); console.log(s); };
let fails = 0; const check = (ok, msg) => { if (!ok) { fails++; log("  FAIL: " + msg); } };
const IT = id => EXAM.items[id];
const skill = id => 0.55 + 0.4 * ((id * 37) % 10) / 10; // per-question chance of a right answer
let NOW = Date.UTC(2026, 10, 3, 18);

function answer(S, id, okp) { const it = IT(id); const ok = rnd() < okp; const g = { ok, sc: ok ? 1 : (it.t === "sata" ? 0.5 : 0) }; api.record(S, id, g, { now: NOW, row: null, label: "x", misc: "" }); NOW += 40e3; return ok; }

// ---------- 1. answer letters ----------
log("\n1. ANSWER POSITIONS (single-answer questions, simulated displays)");
{
  const S = api.newState(); const byK = {}; let prevSlot = null, sameAsPrev = 0, total = 0, repeatSame = 0, repeats = 0, tfRun = 0, tfMax = 0, tfLast = null, tfShown = 0;
  const lastSlotOf = {};
  for (let s = 0; s < 120; s++) {
    const b = api.buildLimited(S, ALL, 40, NOW);
    for (const id of b.ids) {
      const it = IT(id); const pp = api.makePerm(S, it, prevSlot); api.notePerm(S, it, pp);
      if (it.t === "mc" || it.t === "fill") {
        const k = it.o.length; (byK[k] = byK[k] || Array(k).fill(0))[pp.slot]++; total++;
        if (pp.slot === prevSlot) sameAsPrev++;
        if (lastSlotOf[id] !== undefined) { repeats++; if (lastSlotOf[id] === pp.slot) repeatSame++; }
        lastSlotOf[id] = pp.slot; prevSlot = pp.slot;
      } else if (it.t === "tf") { prevSlot = it.a; tfShown++; if (it.a === tfLast) tfRun++; else tfRun = 1; tfLast = it.a; tfMax = Math.max(tfMax, tfRun); }
      else prevSlot = null;
      answer(S, id, skill(id));
    }
    NOW += 20 * 3600e3;
  }
  log(`  ${total} single-answer displays across 120 sessions of 40.`);
  Object.keys(byK).forEach(k => { const a = byK[k]; const n = a.reduce((x, y) => x + y, 0); log(`  ${k} options (${n} shown): ` + a.map((c, i) => `${"ABCDE"[i]} ${(100 * c / n).toFixed(1)}%`).join("  ")); const mx = Math.max(...a), mn = Math.min(...a); check((mx - mn) / n < 0.05, `letters uneven for ${k} options`); });
  log(`  Correct letter same as the previous question: ${sameAsPrev} times.`); check(sameAsPrev === 0, "answer repeated the previous letter");
  log(`  Questions shown again: ${repeats}; answer in the same spot as last time: ${repeatSame}.`); check(repeatSame === 0, "returning question kept its answer spot");
  log(`  True/false shown: ${tfShown}; longest run of identical true/false answers: ${tfMax}.`); check(tfMax <= 2, "3 identical true/false answers in a row");
}
// ---------- 2. true/false balance ----------
log("\n2. TRUE/FALSE BALANCE PER TOPIC");
U.forEach((u, k) => { const tf = EXAM.items.filter(i => i.u === k && i.t === "tf"); const t = tf.filter(i => i.a === 0).length; log(`  ${u}: ${tf.length} statements, ${(100 * t / tf.length).toFixed(0)}% true`); check(t * 2 === tf.length, "tf not half true in " + u); });
{
  // longest identical-answer streak among true/false inside many single-topic sessions
  U.forEach((u, k) => { const S = api.newState(); let mx = 0; for (let s = 0; s < 200; s++) { const b = api.buildLimited(S, [k], 40, NOW); let run = 0, last = null; b.ids.forEach(id => { const it = IT(id); if (it.t !== "tf") return; run = it.a === last ? run + 1 : 1; last = it.a; mx = Math.max(mx, run); }); b.ids.forEach(id => answer(S, id, skill(id))); NOW += 20 * 3600e3; } log(`  ${u}: longest streak of identical true/false answers in 200 sessions: ${mx}`); check(mx <= 2, "tf streak > 2 in " + u); });
}
// ---------- 3. repeats between sessions ----------
log("\n3. SESSIONS IN A ROW (single topics and all topics mixed)");
{
  const S = api.newState();
  // Use the three largest topics: a topic with fewer questions than a session must refill with recent ones.
  const big = U.map((_, k) => k).sort((a, b) => EXAM.items.filter(i => i.u === b).length - EXAM.items.filter(i => i.u === a).length).slice(0, 3);
  const [t0, t1, t2] = big; log(`  single-topic sessions use the 3 largest topics: ${big.map(k => U[k]).join(", ")}`);
  const plan = [[t0], [t1], ALL, [t2], ALL, [t0, t1], [t1], ALL, [t2], [t0], ALL, [t1, t2], ALL, [t0], [t2], ALL];
  let prev = new Set(), totalBack = 0, bad = 0;
  plan.forEach((units, n) => {
    const b = api.buildLimited(S, units, 20, NOW); const back = b.ids.filter(id => prev.has(id));
    const why = back.map(id => api.hiROI(S, id) ? "hi" : api.wrongStreak(S, id) >= 2 ? "miss2" : "OTHER");
    bad += why.filter(w => w === "OTHER").length; totalBack += back.length;
    log(`  session ${String(n + 1).padStart(2)} (${units.length === U.length ? "all topics" : units.map(u => U[u]).join("+")}): ${b.ids.length} questions, ${back.length} from the previous session (${why.filter(w => w === "hi").length} high ROI, ${why.filter(w => w === "miss2").length} consistently missed)${b.parts.recent ? `, ${b.parts.recent} recent fill-ins` : ""}`);
    b.ids.forEach(id => answer(S, id, skill(id))); S.lastSession = b.ids.slice(); prev = new Set(b.ids); NOW += 3 * 3600e3;
  });
  log(`  Came back from the previous session: ${totalBack}; not high ROI or consistently missed: ${bad}.`); check(bad === 0, "a non-high-ROI question repeated from the previous session");
  // exactly once
  const b = api.buildLimited(S, ALL, 60, NOW); check(new Set(b.ids).size === b.ids.length, "limited session repeats a question");
  log(`  A 60-question session asks ${new Set(b.ids).size} distinct questions (each exactly once).`);
}
// ---------- 4. pre-test ----------
log("\n4. PRE-TEST");
{
  const S = api.newState(); const ids = api.buildPretest(S); const per = U.length > 10 ? 2 : 3;
  const cnt = U.map((_, k) => ids.filter(id => IT(id).u === k).length);
  log(`  ${ids.length} questions: ` + U.map((u, k) => `${u} ${cnt[k]}`).join(", ") + `; formats ${[...new Set(ids.map(id => IT(id).t))].join(", ")}`);
  check(cnt.every(c => c === per), "pre-test is not " + per + " per topic");
  const lp = ids.filter(id => IT(id).lp).length; log(`  Last-pass questions in the pre-test: ${lp}`); check(lp === 0, "pre-test contains a last-pass question");
  let rep = 0; for (let i = 1; i < ids.length; i++) if (IT(ids[i]).u === IT(ids[i - 1]).u) rep++; log(`  Same topic twice in a row: ${rep}`); check(rep === 0, "pre-test repeats a topic");
  ids.forEach(id => answer(S, id, skill(id)));
  const lv = api.unitLevels(S, ALL); log("  Ran all " + ids.length + "; levels saved: " + U.map((u, k) => `${u} ${lv[k].pct}% ${api.levelName(lv[k].pct)}`).join(", "));
  check(U.every((_, k) => lv[k].pct !== null), "a topic got no level");
  let lpRep = 0; for (let t = 0; t < 200; t++) { const p = api.buildPretest(api.newState()); lpRep += p.filter(id => IT(id).lp).length; for (let i = 1; i < p.length; i++) if (IT(p[i]).u === IT(p[i - 1]).u) lpRep++; } check(lpRep === 0, "random pre-tests broke a rule"); log("  200 random pre-tests: 0 last-pass questions, 0 topic repeats.");
}
// ---------- 5. timed plans ----------
log("\n5. TIMED MIXED PLANS (with saved history and misses)");
{
  seed = 12345; // each section starts from the same random state, so sections do not affect each other
  const S = api.newState();
  // history: weak in High-risk OB, okay in Intrapartum, strong in Antepartum
  const okBy = U.map((_, k) => [0.9, 0.7, 0.45, 0.85, 0.75][k % 5]);
  for (let r = 0; r < 2; r++) { EXAM.items.forEach(it => answer(S, it.id, okBy[it.u])); NOW += 20 * 3600e3; }
  S.secs = { sum: 50 * 40, n: 40 };
  [30, 45].forEach(m => {
    const b = api.buildTimed(S, ALL, m, NOW); const N = b.ids.length; let rep = 0; for (let i = 1; i < N; i++) if (IT(b.ids[i]).u === IT(b.ids[i - 1]).u) rep++;
    const pct = k => Math.round(100 * b.parts[k] / N);
    log(`  ${m} min at 50 s/question: ${N} questions. Weak topic(s): ${b.weak.map(k => U[k]).join(", ")}. Mix: weak ${b.parts.weak} (${pct("weak")}%), review ${b.parts.review} (${pct("review")}%), new/right-once ${b.parts.new} (${pct("new")}%)${b.parts.extra ? `, extra ${b.parts.extra}` : ""}. Same topic twice in a row: ${rep}.`);
    check(rep === 0, `timed ${m} repeats a topic`); check(Math.abs(pct("weak") - 50) <= 5, `timed ${m} weak share off`);
    check(N === Math.floor(m * 60 / 50), `timed ${m} count off`);
  });
}
// ---------- 6. merge (device sync) ----------
log("\n6. DEVICE MERGE");
{
  const a = api.newState(), b = api.newState(); const id = 5;
  api.record(a, id, { ok: false, sc: 0 }, { now: 1000 }); api.record(b, id, { ok: true, sc: 1 }, { now: 2000 });
  a.stars[3] = { on: true, t: 3000 }; b.stars[3] = { on: false, t: 2500 };
  const m = api.mergeStates(a, b);
  check(m.recs[id].h[m.recs[id].h.length - 1].t === 2000, "merge did not keep newest record"); check(m.stars[3].on === true, "merge star by toggle time");
  log("  Newest answer wins per question; stars go by toggle time: OK");
}
log(fails ? `\n${fails} CHECK(S) FAILED` : "\nAll checks passed.");
fs.writeFileSync("tests/sim-report.txt", out.join("\n") + "\n");
process.exit(fails ? 1 : 0);
