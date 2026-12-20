const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const { join } = require("node:path");
const { test } = require("node:test");

const template = JSON.parse(readFileSync(join(__dirname, "..", "assets", "cards", "days-until.json")));
const [headBlock, subBlock] = template.child.children;
const NOW = new Date(2026, 11, 19, 12, 0, 0);
const SIZE = { title: 22, name: 16, state: 14 };
const DAY = 86400000;

const parse = (value) => {
  if (value == null) return null;
  const m = String(value).match(/^(\d{4})-(\d{2})-(\d{2})(?:[ T](\d{2}):(\d{2})(?::(\d{2}))?)?$/);
  return m ? new Date(+m[1], m[2] - 1, +m[3], +(m[4] ?? 0), +(m[5] ?? 0), +(m[6] ?? 0)) : null;
};
const midnight = (d) => new Date(d.getFullYear(), d.getMonth(), d.getDate());

function scope({ config = {}, entity, states = {}, box = { w: 400, h: 30 } }) {
  return {
    config,
    entity: entity ?? null,
    now: { ms: NOW.getTime() },
    size: SIZE,
    skin: { primary: "primary", text: "text", muted: "muted" },
    box,
    value: null,
    state: (id) => states[id] ?? null,
    len: (v) => String(v ?? "").length,
    min: Math.min,
    max: Math.max,
    floor: Math.floor,
    clamp: (x, lo, hi) => (x == null ? null : Math.min(hi, Math.max(lo, x))),
    str: (v) => String(v),
    num: (v) => (v == null || v === "" || !Number.isFinite(Number(v)) ? null : Number(v)),
    alpha: (c) => c,
    days_until: (v) => {
      const d = parse(v);
      return d ? Math.round((midnight(d) - midnight(NOW)) / DAY) : null;
    },
    minutes_until: (v) => {
      const d = parse(v);
      return d ? Math.trunc((d - NOW) / 60000) : null;
    },
    date: (v, pattern) => {
      const d = parse(v);
      const month = d.toLocaleString("en-US", { month: "short" });
      return pattern === "MMMd" ? `${month} ${d.getDate()}` : `${month} ${d.getDate()}, ${d.getFullYear()}`;
    },
    time: (v) => parse(v).toLocaleTimeString("en-US", { hour: "numeric", minute: "2-digit" }),
  };
}

function evaluate(vars, expression) {
  if (typeof expression !== "string" || !expression.startsWith("=")) return expression;
  // Kiosk Satellite reads a member of null as null, like optional chaining.
  const body = expression.slice(1).replace(/([\w\])])\.(?=[A-Za-z_])/g, "$1?.");
  return Function(...Object.keys(vars), `return (${body});`)(...Object.values(vars));
}

function render(options) {
  const vars = scope(options);
  for (const [key, expression] of Object.entries(template.let)) vars[key] = evaluate(vars, expression);
  const line = (op) => ({ text: evaluate(vars, op.text), size: evaluate(vars, op.size) });
  const head = headBlock.ops.find((op) => evaluate(vars, op.visible));
  return {
    head: line(head),
    sub: evaluate(vars, subBlock.visible) ? line(subBlock.ops[0]).text : null,
    bar: vars.show_bar ? vars.progress : null,
    hold: (value) => {
      const v = { ...vars, value };
      return {
        action: evaluate(v, template.hold.action),
        input: evaluate(v, template.hold.input.type),
        datetime: evaluate(v, template.hold.data.datetime),
      };
    },
  };
}

const helper = (state, { time = false, date = true, timestamp } = {}) => ({
  id: "input_datetime.trip",
  name: "Days till trip",
  domain: "input_datetime",
  unavailable: false,
  state,
  attributes: {
    has_date: date,
    has_time: time,
    timestamp: timestamp ?? (parse(state) ? parse(state).getTime() / 1000 : null),
  },
});
const card = (extra = {}) => ({ entity: "input_datetime.trip", title: "Italy", grid_options: { columns: 6, rows: 2 }, ...extra });
const trip = helper("2027-01-26");
const close = (actual, expected) => assert.ok(Math.abs(actual - expected) < 1e-9, `${actual} != ${expected}`);

test("default card reads as a phrase with the date below", () => {
  const r = render({ config: card(), entity: trip });
  assert.equal(r.head.text, "38 days till Italy");
  assert.equal(r.sub, "Jan 26, 2027");
});

test("big and small text are independent choices", () => {
  const r = render({ config: card({ headline: "countdown", subtext: "name" }), entity: trip });
  assert.deepEqual([r.head.text, r.sub], ["38 days", "Italy"]);
  const s = render({ config: card({ headline: "name", subtext: "till" }), entity: trip });
  assert.deepEqual([s.head.text, s.sub], ["Italy", "till Italy"]);
  assert.equal(render({ config: card({ subtext: "none" }), entity: trip }).sub, null);
  assert.equal(render({ config: card({ headline: "countdown", subtext: "countdown" }), entity: trip }).sub, null);
});

test("text falls back to shorter forms as the card narrows", () => {
  const at = (w) => render({ config: card(), entity: trip, box: { w, h: 30 } }).head.text;
  assert.equal(at(400), "38 days till Italy");
  assert.equal(at(140), "38d till Italy");
  assert.equal(at(40), "38d");
  assert.ok(render({ config: card(), entity: trip, box: { w: 60, h: 20 } }).head.size <= SIZE.title);
});

test("one row combines both lines and always keeps the countdown", () => {
  const row = (w, extra) =>
    render({ config: card({ grid_options: { columns: 6, rows: 1 }, ...extra }), entity: trip, box: { w, h: 24 } }).head.text;
  assert.equal(row(600), "38 days till Italy \u00b7 Jan 26, 2027");
  assert.equal(row(600, { headline: "name", subtext: "countdown" }), "Italy \u00b7 38 days");
  assert.equal(row(30, { headline: "name", subtext: "countdown" }), "38d");
  assert.equal(row(30, { headline: "date", subtext: "none" }), "38d");
});

test("today, passed and timed targets", () => {
  assert.equal(render({ config: card(), entity: helper("2026-12-19") }).head.text, "Italy is today");
  assert.equal(render({ config: card({ headline: "countdown" }), entity: helper("2026-12-19") }).head.text, "Today");
  assert.equal(render({ config: card(), entity: helper("2026-12-01") }).head.text, "Italy has passed");
  const hours = render({ config: card({ headline: "countdown" }), entity: helper("2026-12-19 17:30:00", { time: true }) });
  assert.equal(hours.head.text, "5 hours");
  assert.equal(hours.sub, "Dec 19, 2026 \u00b7 5:30 PM");
  const minute = helper("2026-12-19 12:01:00", { time: true });
  assert.equal(render({ config: card({ headline: "countdown" }), entity: minute }).head.text, "1 minute");
  const soon = helper("2026-12-19 12:00:30", { time: true });
  assert.equal(render({ config: card({ headline: "countdown" }), entity: soon }).head.text, "Less than 1 minute");
});

test("setup problems are named instead of counted", () => {
  assert.equal(render({ config: { grid_options: { columns: 6, rows: 2 } } }).head.text, "Select a date helper");
  assert.equal(render({ config: card() }).head.text, "Date unavailable");
  const r = render({ config: card(), entity: helper("07:00:00", { date: false, time: true, timestamp: 25200 }) });
  assert.equal(r.head.text, "Use a helper with a date");
  assert.equal(r.hold(null).input, "disabled");
  assert.equal(r.hold("2027-01-01").action, "none");
});

test("progress uses the window, or the start date when one is set", () => {
  const bar = (extra, states) => render({ config: card({ progress: true, ...extra }), entity: trip, states }).bar;
  assert.equal(bar({}), 0);
  close(bar({ window_days: 60 }), 22 / 60);
  close(bar({ start_entity: "input_datetime.start" }, { "input_datetime.start": "2026-11-29" }), 20 / 58);
  assert.equal(bar({ start_entity: "input_datetime.start" }, { "input_datetime.start": "2027-01-01" }), 0);
  close(bar({ start_entity: "input_datetime.start", window_days: 60 }, {}), 22 / 60);
  assert.equal(render({ config: card({ progress: true, grid_options: { columns: 6, rows: 1 } }), entity: trip }).bar, null);
});

test("hold edits the helper with the precision it stores", () => {
  assert.deepEqual(render({ config: card(), entity: trip }).hold("2027-02-01"),
    { action: "perform-action", input: "date", datetime: "2027-02-01T00:00:00" });
  assert.deepEqual(render({ config: card(), entity: helper("2026-12-20 05:10:00", { time: true }) }).hold("2026-12-20T00:10:00"),
    { action: "perform-action", input: "datetime", datetime: "2026-12-20T00:10:00" });
  assert.equal(render({ config: card(), entity: trip }).hold(null).action, "none");
});
