# Days until card for Kiosk Satellite

<p align="center">
  <img src="docs/images/layouts.png" width="800" alt="Days until cards in several sizes: 38 days till Italy, 38 days with Italy beneath and a progress bar, Italy with 38 days beneath, and a one-row 38 days till Italy.">
</p>

**38 days till Italy, on the dashboard everyone walks past.**

Point the card at a Home Assistant date helper and name the event. Press and hold the card to change the date right on the kiosk. **Requires Kiosk Satellite 2026.12.22 or newer.**

## Highlights

- **You choose what's big.** Pick the big text and the small text separately: the phrase, the countdown, the event name or the date.
- **Fits any size.** Text scales to the card and switches to shorter forms (`38d till Italy`, `38d`) instead of cutting words off.
- **Progress you can read.** An optional bar fills from a start date, such as when you booked, to the event.
- **Edit by holding.** Press and hold to pick a new date. Cancel leaves the helper untouched.

## Install

[![Install in Kiosk Satellite](https://kiosksatellite.com/img/badges/plugin-add.svg)](https://kiosksatellite.com/redirect/plugin/?repository=dimatx/ks-days-until-card)

Or paste `https://github.com/dimatx/ks-days-until-card` into **Settings → Plugin Manager → Add plugin**. Enable **Days until card** on each kiosk that shows it.

## Set up

1. In Home Assistant, create a **Date and/or time** helper (**Settings → Devices & services → Helpers**) and set the event's date.
2. On a native dashboard, add a card and choose **Days until** from the **Information** group.
3. Pick the helper and type the event name, such as **Italy**.

| Option | Choices | Default |
| --- | --- | --- |
| Date helper | An `input_datetime` helper with a date | — |
| Event name | Any text, such as **Italy** | — |
| Big text | Phrase (**38 days till Italy**), Countdown (**38 days**), Event name, Date | Phrase |
| Small text | Date, Event name, **till Italy**, Countdown, Phrase, None | Date |
| Progress bar | On or off | Off |
| Start date (optional) | A second date helper; the bar fills from this date to the event | — |
| Progress window without a start (days) | 1–365; without a start date, the bar fills over this many final days | 30 |

For **38 days** in big text with **Italy** beneath it, choose **Countdown** and **Event name**.

## What it shows

- **Days, then hours and minutes.** A date-only helper counts calendar days in the kiosk's timezone. A helper with a time switches to hours, then minutes, on the last day.
- **Today and after.** On the date it says **Italy is today**. Afterwards it says **Italy has passed**, never a negative number.
- **Problems in words.** Missing, unavailable or time-only helpers show **Select a date helper**, **Date unavailable** or **Use a helper with a date**.
- **Progress.** With a start date, the bar shows how much of the time since that date has passed. Without one, it starts filling when the event is within the window, so a 38-day countdown with a 30-day window stays empty for another 8 days.

## Layout

Resize with the native grid controls; the card measures its real width.

- **One row:** big and small text share one line. If space is short, the countdown is always kept (`Italy · 38d`, then `38d`).
- **Two rows or more:** big text above small text, with the bar under both. The bar is hidden on one-row cards.
- **Small text** is hidden when it would repeat the big text.

## Privacy

Private by design: the card uses the kiosk's existing Home Assistant connection and sends no data to third parties. Holding the card only calls `input_datetime.set_datetime` on the selected helper, and only after you confirm.

## Development

- Edit `tools/generate_template.py`, then regenerate the card: `python tools/generate_template.py`. Don't edit `assets/cards/days-until.json` by hand.
- Build a local ZIP: `python tools/build.py <path-to-ks-days-until-card>` from the [plugin SDK](https://github.com/jxlarrea/kiosk-satellite-plugins).
- Test: `node --test tests/test_template.js`, then `KS_PLUGIN_SDK=<sdk> python tests/test_package.py` after a build.
- Release: publish a GitHub release tagged `vX.Y.Z`; the **Release** workflow attaches the assets. Never upload them by hand.
- Before directory submission, run the SDK's [Community Plugins check](https://github.com/jxlarrea/kiosk-satellite-plugins#submit-your-plugin).
- See the [changelog](CHANGELOG.md). Report bugs in [Issues](https://github.com/dimatx/ks-days-until-card/issues).

## More Kiosk Satellite plugins

- [Navigation bar](https://github.com/dimatx/kiosk-satellite-navbar) — navigation for pages, menus and camera views
- [Action bar](https://github.com/dimatx/kiosk-satellite-action-bar) — controls for lights, shades, locks and more
- [Live notifications](https://github.com/dimatx/kiosk-satellite-live-notifications) — rotating entity updates on dashboards and screensavers
- [Uptime card](https://github.com/dimatx/kiosk-satellite-uptime-card) — monitor status at a glance
- [Door card](https://github.com/dimatx/kiosk-satellite-door-card) — door and lock status at a glance
- [Vehicle card](https://github.com/dimatx/kiosk-satellite-vehicle-card) — battery, charging and controls for your car
- [Battery card](https://github.com/dimatx/kiosk-satellite-battery-card) — low and critical batteries at a glance
- [Leak card](https://github.com/dimatx/ks-leak-card) — wet, offline and low-battery leak sensors at a glance

## License

MIT. See [LICENSE](LICENSE).
