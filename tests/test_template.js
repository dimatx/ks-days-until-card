const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const { join } = require("node:path");
const { test } = require("node:test");

const template = JSON.parse(readFileSync(join(__dirname, "..", "assets", "cards", "days-until.json")));
const NOW = new Date(2026, 11, 19, 12, 0, 0);
const SIZE = { title: 22, name: 16, state: 14, row: 56, gap: 8 };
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
  return {
    head: { text: vars.line_text, lines: vars.head_lines },
    sub: vars.show_sub ? vars.sub_text : null,
    bar: vars.show_bar ? vars.progress : null,
    rowBar: vars.row_bar ? (vars.inline_ok ? "inline" : "underline") : undefined,
    icon: vars.icon_on,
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

test("each text choice names its big and small text", () => {
  const pair = (layout) => {
    const r = render({ config: card({ layout }), entity: trip });
    return [r.head.text, r.sub];
  };
  assert.deepEqual(pair("phrase"), ["38 days till Italy", null]);
  assert.deepEqual(pair("count_name"), ["38 days", "Italy"]);
  assert.deepEqual(pair("count_date"), ["38 days", "Jan 26, 2027"]);
  assert.deepEqual(pair("name_count"), ["Italy", "38 days"]);
  assert.deepEqual(pair("date_phrase"), ["Jan 26, 2027", "38 days till Italy"]);
});

test("text uses shorter forms as the card narrows, like a tile", () => {
  const at = (columns, rows = 2) => render({ config: card({ grid_options: { columns, rows } }), entity: trip });
  assert.equal(at(12).head.text, "38 days till Italy");
  assert.equal(at(3).head.text, "38 days till Italy");
  assert.equal(at(1).head.text, "38d");
  assert.equal(at(12).icon, true);
  assert.equal(at(2).icon, false);
});

test("one row combines both lines and always keeps the countdown", () => {
  const row = (columns, extra) =>
    render({ config: card({ grid_options: { columns, rows: 1 }, ...extra }), entity: trip }).head.text;
  assert.equal(row(6), "38 days till Italy \u00b7 Jan 26, 2027");
  assert.equal(row(12, { layout: "name_count" }), "Italy \u00b7 38 days");
  assert.equal(row(1, { layout: "name_count" }), "38d");
  assert.equal(row(1, { layout: "date_phrase" }), "38d");
});

test("today, passed and timed targets", () => {
  assert.equal(render({ config: card(), entity: helper("2026-12-19") }).head.text, "Italy is today");
  assert.equal(render({ config: card({ layout: "count_date" }), entity: helper("2026-12-19") }).head.text, "Today");
  assert.equal(render({ config: card(), entity: helper("2026-12-01") }).head.text, "Italy has passed");
  assert.equal(render({ config: card({ layout: "count_date" }), entity: helper("2026-12-01") }).head.text, "Passed");
  const hours = render({ config: card({ layout: "count_date" }), entity: helper("2026-12-19 17:30:00", { time: true }) });
  assert.equal(hours.head.text, "5 hours");
  assert.equal(hours.sub, "Dec 19, 2026 \u00b7 5:30 PM");
  const minute = helper("2026-12-19 12:01:00", { time: true });
  assert.equal(render({ config: card({ layout: "count_date" }), entity: minute }).head.text, "1 minute");
  const soon = helper("2026-12-19 12:00:30", { time: true });
  assert.equal(render({ config: card({ layout: "count_date" }), entity: soon }).head.text, "Less than 1 minute");
});

test("setup problems are named instead of counted", () => {
  assert.equal(render({ config: { grid_options: { columns: 6, rows: 2 } } }).head.text, "Select a date helper");
  assert.equal(render({ config: card() }).head.text, "Date unavailable");
  const r = render({ config: card(), entity: helper("07:00:00", { date: false, time: true, timestamp: 25200 }) });
  assert.equal(r.head.text, "Use a helper with a date");
  assert.equal(r.hold(null).input, "disabled");
  assert.equal(r.hold("2027-01-01").action, "none");
});

test("the progress choice alone decides how the bar fills", () => {
  const bar = (extra, states) => render({ config: card(extra), entity: trip, states }).bar;
  const start = { bar: "start", start_entity: "input_datetime.start" };
  assert.equal(bar({}), null);
  assert.equal(bar({ bar: "final" }), 0);
  close(bar({ bar: "final", final_days: 60 }), 22 / 60);
  close(bar(start, { "input_datetime.start": "2026-11-29" }), 20 / 58);
  assert.equal(bar(start, { "input_datetime.start": "2027-01-01" }), 0);
  assert.equal(bar({ ...start, final_days: 60 }, {}), null);
  close(bar({ ...start, bar: "final", final_days: 60 }, { "input_datetime.start": "2026-11-29" }), 22 / 60);
});

test("one row shows the bar inline when there is room, else as an underline", () => {
  const row = (columns, extra = {}) =>
    render({ config: card({ bar: "final", final_days: 60, grid_options: { columns, rows: 1 }, ...extra }), entity: trip });
  const wide = row(12);
  assert.equal(wide.bar, null);
  assert.equal(wide.rowBar, "inline");
  assert.equal(wide.head.text, "38 days till Italy \u00b7 Jan 26, 2027");
  const narrow = row(3);
  assert.equal(narrow.rowBar, "underline");
  assert.equal(narrow.head.text, "38d till Italy");
  assert.equal(narrow.head.lines, 1);
  assert.equal(row(12, { bar: "off" }).rowBar, undefined);
  assert.equal(render({ config: card({ bar: "final", grid_options: { columns: 6, rows: 1 } }) }).rowBar, undefined);
});

test("hold edits the helper with the precision it stores", () => {
  assert.deepEqual(render({ config: card(), entity: trip }).hold("2027-02-01"),
    { action: "perform-action", input: "date", datetime: "2027-02-01T00:00:00" });
  assert.deepEqual(render({ config: card(), entity: helper("2026-12-20 05:10:00", { time: true }) }).hold("2026-12-20T00:10:00"),
    { action: "perform-action", input: "datetime", datetime: "2026-12-20T00:10:00" });
  assert.equal(render({ config: card(), entity: trip }).hold(null).action, "none");
});
