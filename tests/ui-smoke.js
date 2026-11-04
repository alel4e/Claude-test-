// Drives the built drill in Chromium at phone width: pre-test to the end, a session with every format, fix screen.
const { chromium } = require("playwright");
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 844 }, hasTouch: true });
  const errs = []; p.on("pageerror", e => errs.push(e.message)); p.on("console", m => { if (m.type() === "error" && !/fonts|ERR_/.test(m.text())) errs.push(m.text()); });
  await p.goto("file://" + process.cwd() + "/" + (process.argv[2] || "dist/mn3-drill-offline.html"));
  const shot = n => p.screenshot({ path: `tests/shots/${n}.png`, fullPage: false });
  require("fs").mkdirSync("tests/shots", { recursive: true });
  await shot("01-main");
  async function answerOne() {
    const rev = await p.$('[data-act="reveal"]'); if (rev) await rev.click();
    const num = await p.$("#numIn"); if (num) { await num.fill("2"); }
    const nSel = (await p.$$("select")).length;
    for (let k = 0; k < nSel; k++) { const sel = (await p.$$("select"))[k]; const opts = await sel.$$eval("option", o => o.map(x => x.value || x.textContent).filter(v => v !== "" && v !== "Choose..." && v !== "choose")); if (opts.length) await sel.selectOption({ index: 1 }); }
    const order = await p.$$('[data-act="order"]'); for (let i = 0; i < order.length; i++) { const o = await p.$('[data-act="order"]'); if (o) await o.click(); }
    const pick = await p.$('[data-act="pick"],[data-act="pickRow"]'); if (pick) await pick.click();
    const tick = await p.$$('[data-act="tick"]'); if (tick.length) { await tick[0].click(); await (await p.$$('[data-act="tick"]'))[1].click(); }
    await p.click('[data-act="check"]');
    const v = await p.$eval("#verdict .head", e => e.textContent);
    return v;
  }
  await p.click('[data-act="preStart"]');
  const verdicts = [];
  for (let i = 0; i < 40; i++) { verdicts.push(await answerOne()); if (i === 0) await shot("02-verdict"); const n = await p.$('[data-act="next"]'); await n.click(); if (await p.$("table")) break; }
  await shot("03-preresults");
  const lvl = await p.$$eval("table tr", r => r.slice(1).map(x => x.textContent.trim()));
  console.log("pre-test verdicts:", verdicts.join(" | ")); console.log("levels:", lvl);
  await p.click('[data-act="main"]');
  await p.click('[data-act="len"][data-v="10"]'); await p.click('[data-act="start"]');
  const types = new Set(); let thinkSeen = false;
  for (let i = 0; i < 40; i++) {
    if (await p.$('[data-act="reveal"]')) thinkSeen = true;
    if (await p.$('[data-act="cardNext"]')) { await p.click('[data-act="cardNext"]'); continue; }
    const v = await answerOne(); types.add(v);
    const w = await p.evaluate(() => document.documentElement.scrollWidth > window.innerWidth); if (w) errs.push("horizontal scroll at question " + i);
    if (i === 3) await shot("04-session-verdict");
    const n = await p.$('[data-act="next"]'); if (!n) break; await n.click();
    if (await p.$("h1.num")) break;
  }
  await shot("05-results");
  console.log("think-first shown:", thinkSeen, " verdict kinds:", [...types].join(", "));
  await p.click('[data-act="fix"]'); await shot("06-fix");
  await p.click('[data-act="main"]'); await p.click('[data-act="readme"]'); await shot("07-readme");
  // reload resume
  await p.click('[data-act="main"]'); await p.click('[data-act="len"][data-v="5"]'); await p.click('[data-act="start"]');
  await p.reload(); const resume = await p.$('[data-act="resume"]'); console.log("resume offered after reload:", !!resume);
  console.log(errs.length ? "ERRORS:\n" + errs.join("\n") : "no script errors");
  await b.close();
})();
