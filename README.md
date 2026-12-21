<div align="center">

<img src="assets/icon.png" width="96" alt="Days until card">

# Days until card for Kiosk Satellite

### 38 days till Italy, on the dashboard everyone walks past.

<p>
<a href="https://github.com/jxlarrea/kiosk-satellite"><img src="https://img.shields.io/badge/Kiosk%20Satellite-2026.12.22%2B-41BDF5.svg" alt="Kiosk Satellite 2026.12.22 or newer"></a>
<a href="https://github.com/dimatx/ks-days-until-card/releases/latest"><img src="https://img.shields.io/github/v/release/dimatx/ks-days-until-card?label=Release&color=e2702f" alt="The latest release"></a>
<a href="https://github.com/dimatx/ks-days-until-card/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-green.svg" alt="MIT license"></a>
</p>

A [Kiosk Satellite](https://github.com/jxlarrea/kiosk-satellite) plugin that adds a countdown card to native dashboards, driven by a Home Assistant date helper.

<p>
<a href="https://kiosksatellite.com/redirect/plugin/?repository=dimatx/ks-days-until-card"><img src="https://kiosksatellite.com/img/badges/plugin-add.svg" alt="Install in Kiosk Satellite"></a>
</p>

<p>
<a href="https://github.com/dimatx/ks-days-until-card#get-started">Get started</a> &middot;
<a href="https://github.com/dimatx/ks-days-until-card#what-it-shows">What it shows</a> &middot;
<a href="https://github.com/dimatx/ks-days-until-card#settings">Settings</a> &middot;
<a href="https://github.com/dimatx/ks-days-until-card/blob/main/CHANGELOG.md">Changelog</a> &middot;
<a href="https://github.com/dimatx/ks-days-until-card#contributing">Contributing</a>
</p>

<p>
<img src="docs/images/layouts.png" width="800" alt="Days until cards in several sizes: 38 days till Italy over the date, 38 days over Italy with a progress bar, Italy over 38 days, and a one-row card with an inline progress bar.">
</p>

</div>

## Features

- **Looks like your other tiles.** Same icon, text sizes and font as built-in cards, following each display's text size.
- **Fits any size.** Narrow cards switch to shorter forms (`38d till Italy`, `38d`) and the countdown always stays.
- **Progress you can read.** An optional bar fills from a start date, such as when you booked, or starting a set number of days before the event. One-row cards show it too.
- **Edit by holding.** Hold to pick a new date. Cancel leaves the helper untouched.

Also built in:

- 🕐 **Hours and minutes** on the last day, with the countdown in the kiosk's timezone.
- 🔤 **Six text layouts** to choose which line comes first.
- ✅ **Clear states.** *Italy is today*, *Italy has passed* and plain prompts for a missing helper, never a negative number.

<details>
<summary><b>Every feature in detail</b></summary>

- **Native look.** Uses the same icon, text sizes and font as built-in cards and follows each display's text size. Text wraps, then ends with "…", like built-in tiles.
- **Responsive text.** One-row cards join both lines (`Italy · 38d`, then `38d`). Two or more rows stack the main line over the line below, and one or two columns drop the icon. The line below is hidden when it would repeat the main line.
- **Six text layouts.** Choose which of the event, the date and the countdown come first.
- **Progress bar.** Off, filling from a start date helper, or starting a set number of days before the event (1 to 365, 30 by default).
- **Accurate counting.** Days count in the kiosk's timezone. On the last day with a time set, the card shows hours, then minutes.
- **Edit on the kiosk.** Hold the card to pick a new date. The card calls `input_datetime.set_datetime` on your helper, and only after you confirm.
- **Plain failure states.** A missing, unavailable or time-only helper says **Select a date helper**, **Date unavailable** or **Use a helper with a date**.

</details>

## Get started

You need Kiosk Satellite **2026.12.22** or newer and a Home Assistant **Date and/or time** helper.

1. **Install it** with the badge above, or add `https://github.com/dimatx/ks-days-until-card` under **Settings → Plugin Manager → Add plugin**.
2. **Enable it** by turning on **Days until card** on each kiosk.
3. **Create the helper.** In Home Assistant, add a **Date and/or time** helper (**Settings → Devices & services → Helpers**) and set the event's date.
4. **Add the card.** On a native dashboard, choose **Add card → Days until**, pick the helper and enter the event name, such as **Italy**.

## What it shows

| Situation | Card |
| --- | --- |
| More than a day away | Days, counted in the kiosk's timezone. |
| On the last day, with a time set | Hours, then minutes. |
| The day itself | **Italy is today** |
| After the date | **Italy has passed** (or **Passed**), never a negative number. |
| Missing, unavailable or time-only helper | **Select a date helper**, **Date unavailable** or **Use a helper with a date** |

**From a start date** fills with the share of time from the start date to the event that has passed, and hides while the start date is missing. **Starts N days before** starts filling N days before the event, so with N = 30, a 38-day countdown stays empty for 8 more days.

## Settings

| Setting | What it does |
| --- | --- |
| Date helper | The `input_datetime` helper with the event's date |
| Event name | Such as **Italy**. Empty uses the helper's name |
| Text | What the card says. The first part is the main line, the second the line below |
| Progress bar | **Off**, **From a start date** or **Starts N days before** |
| Start date helper | Where the bar starts. Used only by **From a start date** |
| Start filling (days before) | N: how many days before the event the bar starts filling. Used only by **Starts N days before**. 30 by default |

<details>
<summary><b>Text layouts and card sizes</b></summary>

| Text | Shows |
| --- | --- |
| Days till event, then date *(default)* | **38 days till Italy** over Jan 26, 2027 |
| Days till event only | **38 days till Italy** |
| Days left, then event | **38 days** over Italy |
| Days left, then date | **38 days** over Jan 26, 2027 |
| Event, then days left | **Italy** over 38 days |
| Date, then days till event | **Jan 26, 2027** over 38 days till Italy |

| Card size | Shows |
| --- | --- |
| One row | Both lines joined on one line, shortening to keep the countdown (`Italy · 38d`, then `38d`). The bar sits beside the text when there is room, else under it. |
| Two or more rows | The main line over the line below, with the bar under both. |
| One or two columns | No icon. |

</details>

## Where data goes

The card uses the kiosk's existing Home Assistant connection and sends nothing elsewhere. Holding the card calls `input_datetime.set_datetime` on the helper you chose, and only after you confirm.

## Contributing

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
