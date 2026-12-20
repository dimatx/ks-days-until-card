"""Generate assets/cards/countdown.json. The fit chains are long, repeated expressions."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
K = 0.56  # average bold glyph width per em, checked on device


def fits(text, size, least):
    return f"min({size}, box.w * 0.94 / (len({text}) * {K})) >= {least}"


def chain(candidates, size, least):
    """The first candidate that fits at `least` or larger, else the last one."""
    expr = candidates[-1]
    for c in reversed(candidates[:-1]):
        expr = f"{fits(c, size, least)} ? {c} : ({expr})"
    return expr


def line(candidates, size, least, weight, color):
    pick = chain(candidates, size, least)
    return {
        "type": "text",
        "x": "=box.w / 2",
        "y": "=box.h / 2",
        "align": "center",
        "baseline": "middle",
        "weight": weight,
        "fill": f"={color}",
        "text": f"={pick}",
        "size": f"=max(1, min({size}, box.w * 0.94 / (len({pick}) * {K})))",
    }


LET = {
    "columns": "=config.grid_options.columns ?? 6",
    "rows": "=config.grid_options.rows ?? 2",
    "tiny": "=columns <= 2",
    "one_row": "=rows == 1",
    "tall": "=rows != 'auto' && rows >= 3",
    "headline": "=config.headline ?? 'phrase'",
    "subtext": "=config.subtext ?? 'date'",
    "title": "=config.title || entity.name || 'Event'",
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
    "main_size": "=one_row ? size.name * 1.15 : headline == 'phrase' || !valid ? (tall ? size.title * 1.35 : size.title) : (tall ? size.title * 1.7 : size.title * 1.3)",
    "min_size": "=one_row ? size.state * 0.9 : size.state",
    "sub_size": "=size.state",
    "main_color": "=upcoming || today ? skin.primary : skin.text",
    "show_sub": "=!one_row && sub_full != ''",
    "show_bar": "=config.progress == true && !one_row && valid",
    "window": "=clamp(num(config.window_days) ?? 30, 1, 365)",
    "days_left": "=timed ? left_ms / 86400000 : calendar_days",
    "start_id": "=config.start_entity ?? ''",
    "start_state": "=start_id != '' ? state(start_id) : null",
    "start_ago": "=start_state == null ? null : timed ? (minutes_until(start_state) == null ? null : -minutes_until(start_state) / 1440) : (days_until(start_state) == null ? null : -days_until(start_state))",
    "from_start": "=start_ago != null && start_ago + days_left > 0",
    "progress": "=!valid ? 0 : from_start ? clamp(start_ago / (start_ago + days_left), 0, 1) : clamp(1 - days_left / window, 0, 1)",
}

two_lines = line(["head_full", "head_mid", "head_short"], "main_size", "min_size", "bold", "main_color")
two_lines["visible"] = "=!one_row"
one_line = line(["row_full", "row_head", "row_mid", "row_core", "short"], "main_size", "min_size", "bold", "main_color")
one_line["visible"] = "=one_row"
small = line(["sub_full", "sub_mid"], "sub_size", "sub_size * 0.8", "normal", "skin.muted")

TEMPLATE = {
    "type": "box",
    "align": "center",
    "padding": "=tiny ? [4, 3] : one_row ? [2, 8] : [8, columns <= 3 ? 6 : 12]",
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
        "type": "column",
        "align": "stretch",
        "justify": "center",
        "children": [
            {"type": "vector", "height": "=main_size * 1.3", "ops": [two_lines, one_line]},
            {"type": "vector", "visible": "=show_sub", "height": "=sub_size * 1.45", "ops": [small]},
            {
                "type": "box",
                "visible": "=show_bar",
                "padding": [7, 0, 0, 0],
                "child": {
                    "type": "progress",
                    "value": "=progress",
                    "height": "=tall ? 6 : 4",
                    "color": "=skin.primary",
                    "track": "=alpha(skin.primary, 0.18)",
                },
            },
        ],
    },
}

if __name__ == "__main__":
    out = ROOT / "assets" / "cards" / "days-until.json"
    out.write_text(json.dumps(TEMPLATE, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(out)
