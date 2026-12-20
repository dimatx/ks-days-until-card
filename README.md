# Days until card for Kiosk Satellite

<p align="center">
  <img src="docs/images/layouts.png" width="800" alt="Days until cards in several sizes, showing 38 days till Italy as a phrase, a countdown, an event name and a one-row line.">
</p>

**38 days till Italy, on the dashboard everyone walks past.**

Point the card at a Home Assistant date helper and name the event. Hold the card to change the date on the kiosk. **Requires Kiosk Satellite 2026.12.22 or newer.**

## Highlights

- **You choose what's big.** Pick the big and small text separately: the phrase, countdown, event name or date.
- **Fits any size.** Text scales to the card and switches to shorter forms (`38d till Italy`, `38d`) instead of cutting words off.
- **Progress you can read.** An optional bar fills from a start date, such as when you booked, to the event.
- **Edit by holding.** Hold to pick a new date. Cancel leaves the helper untouched.

## Install

[![Install in Kiosk Satellite](https://kiosksatellite.com/img/badges/plugin-add.svg)](https://kiosksatellite.com/redirect/plugin/?repository=dimatx/ks-days-until-card)

Or add `https://github.com/dimatx/ks-days-until-card` under **Settings → Plugin Manager → Add plugin**. Enable **Days until card** on each kiosk.

## Set up

1. In Home Assistant, create a **Date and/or time** helper (**Settings → Devices & services → Helpers**) and set the event's date.
2. On a native dashboard, choose **Add card → Days until**.
3. Pick the helper and enter the event name, such as **Italy**.

| Setting | Choices | Default |
| --- | --- | --- |
| Date helper | An `input_datetime` helper with a date | — |
| Event name | Any text, such as **Italy** | — |
| Big text | **Phrase** (38 days till Italy), **Countdown** (38 days), **Event name**, **Date** | Phrase |
| Small text | **Date**, **Event name**, **till Italy**, **Countdown**, **Phrase**, **None** | Date |
| Progress bar | On or off | Off |
| Start date | Optional second date helper; the bar fills from it to the event | — |
| Progress window (days) | 1–365. Without a start date, the bar fills over the last N days | 30 |

For **38 days** over **Italy**, set Big text to **Countdown** and Small text to **Event name**.

## What it shows

| Situation | Card |
| --- | --- |
| More than a day away | Days, counted in the kiosk's timezone. |
| On the last day, with a time set | Hours, then minutes. |
| The day itself | **Italy is today** |
| After the date | **Italy has passed**, never a negative number. |
| Missing, unavailable or time-only helper | **Select a date helper**, **Date unavailable** or **Use a helper with a date** |

With a start date, the bar shows how much of the time since then has passed. Without one, it starts filling inside the progress window, so a 38-day countdown with a 30-day window stays empty for 8 days.

## Layout

| Card size | Shows |
| --- | --- |
| One row | Big and small text on one line, shortening to keep the countdown (`Italy · 38d`, then `38d`). No bar. |
| Two or more rows | Big text over small text, with the bar beneath. |

Small text is hidden when it would repeat the big text. Resize with the native grid controls; the card measures its real width.

## Privacy

Private by design: the card uses the kiosk's existing Home Assistant connection and sends nothing elsewhere. Holding the card calls `input_datetime.set_datetime` on the helper you chose, and only after you confirm.

## Development

- Edit `tools/generate_template.py` and run it to regenerate `assets/cards/days-until.json`; don't edit the JSON by hand.
- Build a ZIP: `python tools/build.py <path-to-this-repo>` from the [plugin SDK](https://github.com/jxlarrea/kiosk-satellite-plugins).
- Test: `node --test tests/test_template.js`, then `KS_PLUGIN_SDK=<sdk> python tests/test_package.py` after a build.
- Release: publish a `vX.Y.Z` release and the **Release** workflow attaches the assets. Never upload them by hand.
- See the [changelog](CHANGELOG.md). Report bugs in [Issues](https://github.com/dimatx/ks-days-until-card/issues).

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
