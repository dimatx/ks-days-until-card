# Days until card for Kiosk Satellite

<p align="center">
  <img src="docs/images/layouts.png" width="800" alt="Days until cards in several sizes: 38 days till Italy over the date, 38 days over Italy with a progress bar, Italy over 38 days, and a one-row card with an inline progress bar.">
</p>

**38 days till Italy, on the dashboard everyone walks past.**

Point the card at a Home Assistant date helper and name the event. Hold the card to change the date on the kiosk. **Requires Kiosk Satellite 2026.12.22 or newer.**

## Highlights

- **Looks like your other tiles.** Same icon, text sizes and font as built-in cards, following each display's text size.
- **Fits any size.** Narrow cards switch to shorter forms (`38d till Italy`, `38d`) and the countdown always stays.
- **Progress you can read.** An optional bar fills from a start date, such as when you booked, or over the last weeks. One-row cards show it too.
- **Edit by holding.** Hold to pick a new date. Cancel leaves the helper untouched.

## Install

[![Install in Kiosk Satellite](https://kiosksatellite.com/img/badges/plugin-add.svg)](https://kiosksatellite.com/redirect/plugin/?repository=dimatx/ks-days-until-card)

Or add `https://github.com/dimatx/ks-days-until-card` under **Settings → Plugin Manager → Add plugin**. Enable **Days until card** on each kiosk.

## Set up

1. In Home Assistant, create a **Date and/or time** helper (**Settings → Devices & services → Helpers**) and set the event's date.
2. On a native dashboard, choose **Add card → Days until**.
3. Pick the helper and enter the event name, such as **Italy**.

| Setting | What it does |
| --- | --- |
| Date helper | The `input_datetime` helper with the event's date |
| Event name | Such as **Italy**. Empty uses the helper's name |
| Text (main / below) | One choice sets both lines, written *main / below* |
| Progress bar | **Off**, **From a start date** or **Starts N days before** |
| Start date | Where the bar starts. Used only by **From a start date** |
| Start filling (days before) | N: how many days before the event the bar starts filling. Used only by **Starts N days before**. 30 by default |

| Text (main / below) | Shows |
| --- | --- |
| Time till event / date *(default)* | **38 days till Italy** over Jan 26, 2027 |
| Time till event / nothing | **38 days till Italy** |
| Time left / event | **38 days** over Italy |
| Time left / till event | **38 days** over till Italy |
| Time left / date | **38 days** over Jan 26, 2027 |
| Event / time left | **Italy** over 38 days |
| Date / time till event | **Jan 26, 2027** over 38 days till Italy |

## What it shows

| Situation | Card |
| --- | --- |
| More than a day away | Days, counted in the kiosk's timezone. |
| On the last day, with a time set | Hours, then minutes. |
| The day itself | **Italy is today** |
| After the date | **Italy has passed**, never a negative number. |
| Missing, unavailable or time-only helper | **Select a date helper**, **Date unavailable** or **Use a helper with a date** |

**From a start date** fills with the share of time from the start date to the event that has passed, and hides while the start date is missing. **Starts N days before** starts filling that many days before the event, so with N = 30, a 38-day countdown stays empty for 8 more days.

## Layout

| Card size | Shows |
| --- | --- |
| One row | Both lines joined on one line, shortening to keep the countdown (`Italy · 38d`, then `38d`). The bar sits beside the text when there is room, else under it. |
| Two or more rows | The main line over the line below, with the bar under both. |
| One or two columns | No icon. |

The line below is hidden when it would repeat the main line. Text wraps, then ends with "…", like built-in tiles.

## Privacy

Private by design: the card uses the kiosk's existing Home Assistant connection and sends nothing elsewhere. Holding the card calls `input_datetime.set_datetime` on the helper you chose, and only after you confirm.

## Development

- **Test:** `node --test tests/test_template.js`, then `KS_PLUGIN_SDK=<sdk> python tests/test_package.py` after a build.
- **Build:** edit `tools/generate_template.py` (not the generated JSON) and run it. Then `python tools/build.py <path-to-this-repo>` from the [plugin SDK](https://github.com/jxlarrea/kiosk-satellite-plugins).
- **Release:** publish a `vX.Y.Z` release and the **Release** workflow attaches the assets. Never upload them by hand.
- **More:** [changelog](CHANGELOG.md) and [Issues](https://github.com/dimatx/ks-days-until-card/issues).

## More Kiosk Satellite plugins

- [Navigation bar](https://github.com/dimatx/kiosk-satellite-navbar) — navigation for pages, menus and camera views
- [Action bar](https://github.com/dimatx/kiosk-satellite-action-bar) — controls for lights, shades, locks and more
- [Live notifications](https://github.com/dimatx/kiosk-satellite-live-notifications) — rotating entity updates on dashboards and screensavers
- [Uptime card](https://github.com/dimatx/kiosk-satellite-uptime-card) — monitor status at a glance
- [Door card](https://github.com/dimatx/kiosk-satellite-door-card) — door and lock status at a glance
- [Vehicle card](https://github.com/dimatx/kiosk-satellite-vehicle-card) — battery, charging and controls for your car
- [Battery card](https://github.com/dimatx/kiosk-satellite-battery-card) — low and critical batteries at a glance
- [Leak card](https://github.com/dimatx/ks-leak-card) — leak and battery status at a glance

## License

MIT. See [LICENSE](LICENSE).
