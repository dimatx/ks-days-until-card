"""Generate assets/cards/days-until.json. The text choices are long, repeated expressions."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Estimated room for text: logical pixels per grid column, and average glyph width per em.
COL_W = 62
K = 0.56


def chain(candidates, budget):
    """The first candidate no longer than `budget` characters, else the last one."""
    expr = candidates[-1]
    for c in reversed(candidates[:-1]):
        expr = f"len({c}) <= {budget} ? {c} : ({expr})"
    return expr


ROW = ["row_full", "row_head", "row_mid", "row_core", "short"]

LET = {
    "columns": "=config.grid_options.columns ?? 6",
    "rows": "=config.grid_options.rows ?? 2",
    "tiny": "=columns <= 2",
    "one_row": "=rows == 1",
    "tall": "=rows != 'auto' && rows >= 3",
    "layout": "=config.layout ?? 'phrase_date'",
    "headline": "=layout == 'name_count' ? 'name' : layout == 'date_phrase' ? 'date' : layout == 'phrase_date' || layout == 'phrase' ? 'phrase' : 'countdown'",
    "subtext": "=layout == 'phrase' ? 'none' : layout == 'count_name' ? 'name' : layout == 'count_till' ? 'till' : layout == 'name_count' ? 'countdown' : layout == 'date_phrase' ? 'phrase' : 'date'",
    "title": "=config.title || entity.name || 'Event'",
    "bar_mode": "=config.bar ?? 'off'",
    "configured": "=config.entity != null && config.entity != ''",
    "editable": "=entity.domain == 'input_datetime' && !entity.unavailable && entity.attributes.has_date == true",
    "timed": "=entity.attributes.has_time == true",
    "stamp": "=num(entity.attributes.timestamp)",
    "calendar_days": "=editable && !timed ? days_until(entity.state) : null",
    "left_ms": "=editable && timed && stamp != null ? stamp * 1000 - now.ms : null",
    "valid": "=calendar_days != null || left_ms != null",
    "done": "=valid && (timed ? left_ms <= 0 : calendar_days < 0)",
    "today": "=valid && !timed && calendar_days == 0",
    "upcoming": "=valid && !done && !today",
    "minutes": "=timed && upcoming ? floor(left_ms / 60000) : 0",
    "days": "=timed ? floor(minutes / 1440) : calendar_days",
    "hours": "=floor(minutes / 60)",
    "amount": "=days >= 1 ? days : hours >= 1 ? hours : minutes",
    "unit": "=days >= 1 ? 'day' : hours >= 1 ? 'hour' : 'minute'",
    "duration": "=minutes == 0 && timed ? 'Less than 1 minute' : str(amount) + ' ' + unit + (amount == 1 ? '' : 's')",
    "status": "=!configured ? 'Select a date helper' : entity == null || entity.unavailable ? 'Date unavailable' : !editable ? 'Use a helper with a date' : 'Date unavailable'",
    "short": "=!valid ? '\u2014' : done ? 'Done' : today ? 'Today' : timed && minutes == 0 ? '<1m' : str(amount) + (unit == 'day' ? 'd' : unit == 'hour' ? 'h' : 'm')",
    "date_label": "=valid ? date(entity.state, 'yMMMd') + (timed ? ' \u00b7 ' + time(entity.state) : '') : ''",
    "date_short": "=valid ? date(entity.state, 'MMMd') : ''",
    "t_count": "=upcoming ? duration : today ? 'Today' : 'Time passed'",
    "t_phrase": "=upcoming ? duration + ' till ' + title : today ? title + ' is today' : title + ' has passed'",
    "t_phrase_mid": "=upcoming ? short + ' till ' + title : t_count",
    "t_till": "=upcoming ? 'till ' + title : title",
    "head_full": "=!valid ? status : headline == 'countdown' ? t_count : headline == 'name' ? title : headline == 'date' ? date_label : t_phrase",
    "head_mid": "=!valid ? status : headline == 'countdown' ? short : headline == 'name' ? title : headline == 'date' ? date_short : t_phrase_mid",
    "head_short": "=!valid ? short : headline == 'name' ? title : headline == 'date' ? date_short : short",
    "sub_kind": "=subtext == headline ? 'none' : subtext",
    "sub_full": "=!valid ? (configured && sub_kind != 'none' && headline != 'name' ? title : '') : sub_kind == 'none' ? '' : sub_kind == 'name' ? title : sub_kind == 'till' ? t_till : sub_kind == 'countdown' ? t_count : sub_kind == 'phrase' ? t_phrase : date_label",
    "sub_mid": "=!valid ? sub_full : sub_kind == 'countdown' ? short : sub_kind == 'phrase' ? t_phrase_mid : sub_kind == 'date' ? date_short : sub_full",
    "row_full": "=sub_full == '' ? head_full : head_full + ' \u00b7 ' + sub_full",
    "row_mid": "=sub_mid == '' ? head_mid : head_mid + ' \u00b7 ' + sub_mid",
    "labelled": "=valid && (headline == 'name' || headline == 'date')",
    "row_head": "=labelled ? row_full : head_full",
    "row_core": "=labelled ? short : head_mid",
    "rows_n": "=rows == 'auto' ? 2 : rows",
    "icon_on": "=columns > 2",
    "line_chars": f"=max(3, floor((columns * {COL_W} - (icon_on ? (one_row ? 36 : 44) : 0) - (one_row ? 21 : 26)) / ({K} * size.name)))",
    "main_color": "=valid ? skin.text : skin.muted",
    "icon_color": "=upcoming || today ? skin.primary : skin.muted",
    "window": "=clamp(num(config.final_days) ?? 30, 1, 365)",
    "days_left": "=timed ? left_ms / 86400000 : calendar_days",
    "start_id": "=bar_mode == 'start' ? (config.start_entity ?? '') : ''",
    "start_state": "=start_id != '' ? state(start_id) : null",
    "start_ago": "=start_state == null ? null : timed ? (minutes_until(start_state) == null ? null : -minutes_until(start_state) / 1440) : (days_until(start_state) == null ? null : -days_until(start_state))",
    "from_start": "=start_ago != null && start_ago + days_left > 0",
    "progress": "=!valid ? 0 : bar_mode == 'start' ? (from_start ? clamp(start_ago / (start_ago + days_left), 0, 1) : 0) : clamp(1 - days_left / window, 0, 1)",
    "bar_on": "=valid && (bar_mode == 'final' || (bar_mode == 'start' && from_start))",
    "show_bar": "=bar_on && !one_row",
    "row_bar": "=bar_on && one_row",
    "show_sub": "=!one_row && sub_full != ''",
    "inline_ok": "=row_bar && len(row_core) <= floor(line_chars * 0.6)",
    "head_lines": "=one_row ? (row_bar && !inline_ok ? 1 : clamp(floor((size.row - 8) / (size.name * 1.1)), 1, 2)) : clamp(floor((rows_n * size.row + (rows_n - 1) * size.gap - 24 - (show_sub ? size.state * 1.1 + 4 : 0) - (show_bar ? 10 : 0)) / (size.name * 1.15)), 1, 3)",
    "row_budget": "=inline_ok ? floor(line_chars * 0.6) : line_chars * head_lines",
    "row_text": "=" + chain(ROW, "row_budget"),
    "head_text": "=" + chain(["head_full", "head_mid", "head_short"], "line_chars * head_lines"),
    "line_text": "=one_row ? row_text : head_text",
    "sub_text": "=" + chain(["sub_full", "sub_mid"], "floor(line_chars * size.name / size.state)"),
}

ROWS1 = "config.grid_options.rows == 1"
NARROW = "(config.grid_options.columns ?? 6) <= 6"
track = "=alpha(skin.primary, 0.18)"


def bar(height, visible, flex=False, pad=None):
    b = {"type": "progress", "value": "=progress", "height": height, "radius": 999,
          "color": "=skin.primary", "track": track}
    box = {"type": "box", "visible": visible, "child": b}
    if pad:
        box["padding"] = pad
    if flex:
        box["flex"] = 1
    return box


main_text = {
    "type": "text",
    "text": "=line_text",
    "size": "=size.name",
    "weight": "semibold",
    "line_height": f"={ROWS1} ? 1.1 : 1.15",
    "max_lines": "=head_lines",
    "color": "=main_color",
}

TEMPLATE = {
    "type": "box",
    "padding": f"={ROWS1} ? [4, 8, 4, 13] : {NARROW} ? [8, 10] : [10, 16]",
    "radius": "=size.radius",
    "let": LET,
    "hold": {
        "action": "=editable && value != null ? 'perform-action' : 'none'",
        "perform_action": "input_datetime.set_datetime",
        "target": {"entity_id": "=entity.id"},
        "data": {"datetime": "=value == null ? null : timed ? value : value + 'T00:00:00'"},
        "input": {
            "type": "=editable ? (timed ? 'datetime' : 'date') : 'disabled'",
            "title": "='Change date: ' + title",
            "value": "=valid ? entity.state : null",
        },
    },
    "child": {
        "type": "row",
        "gap": f"={ROWS1} ? 10 : {NARROW} ? 8 : 12",
        "align": "center",
        "children": [
            {
                "type": "box",
                "visible": "=icon_on",
                "width": f"={ROWS1} ? 26 : 32",
                "height": f"={ROWS1} ? 26 : 32",
                "radius": 999,
                "fill": "=alpha(icon_color, 0.18)",
                "child": {
                    "type": "icon",
                    "icon": "=entity.icon ?? 'mdi:calendar-clock'",
                    "size": f"={ROWS1} ? 18 : {NARROW} ? 20 : 22",
                    "color": "=icon_color",
                },
            },
            {
                "type": "column",
                "flex": 1,
                "align": "stretch",
                "justify": "center",
                "gap": f"={ROWS1} ? 0 : 4",
                "children": [
                    {**main_text, "visible": "=!inline_ok"},
                    {
                        "type": "row",
                        "visible": "=inline_ok",
                        "gap": 12,
                        "align": "center",
                        "children": [{**main_text, "max_lines": 1}, bar(4, True, flex=True)],
                    },
                    {"type": "text", "visible": "=show_sub", "text": "=sub_text", "size": "=size.state",
                      "line_height": 1.1, "max_lines": 1, "color": "=skin.muted"},
                    bar(3, "=row_bar && !inline_ok", pad=[3, 0, 0, 0]),
                    bar(4, "=show_bar", pad=[4, 0, 0, 0]),
                ],
            },
        ],
    },
}

if __name__ == "__main__":
    out = ROOT / "assets" / "cards" / "days-until.json"
    out.write_text(json.dumps(TEMPLATE, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(out)
