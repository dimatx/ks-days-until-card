# Changelog

## [0.2.3](https://github.com/dimatx/ks-days-until-card/releases/tag/v0.2.3)

- Clearer wording. **Text** options read as the main line, then the line below, such as *Days left, then event*. Saved choices are unchanged.
- *Days left / till event* was removed; cards that used it go back to *Days till event, then date*.
- A passed event says **Passed** instead of "Time passed" or "Done".
- The event name field says it uses the helper's name when empty, and **Start date** is now **Start date helper**.

## [0.2.2](https://github.com/dimatx/ks-days-until-card/releases/tag/v0.2.2)

- Clearer progress bar wording: **From a start date** or **Starts N days before**, with N set in **Start filling (days before)**. Saved choices are unchanged.

## [0.2.1](https://github.com/dimatx/ks-days-until-card/releases/tag/v0.2.1)

- **From start date** shows its progress bar again.

## [0.2.0](https://github.com/dimatx/ks-days-until-card/releases/tag/v0.2.0)

- **Settings changed; check each card.** **Big text** and **Small text** are now one **Text (main / below)** choice, such as *Time left / event*, so the two lines can't conflict. Cards start on *Time till event / date*.
- **Progress bar** is now **Off**, **From start date** or **Over final days**. **Start date** and **Final days** apply only to their own choice. Turn the bar on again on cards that had it.
- The card now looks like built-in tiles: an icon, then text in the dashboard's name and state sizes and font. It follows each display's text size, which the old drawn text ignored.
- One-row cards show the progress bar: beside the text when there is room, else under it.

## [0.1.1](https://github.com/dimatx/ks-days-until-card/releases/tag/v0.1.1)

- Redrawn plugin icon. Shorter README and settings labels.

## [0.1.0](https://github.com/dimatx/ks-days-until-card/releases/tag/v0.1.0)

- First release: **Days until** card for a Home Assistant `input_datetime` helper, such as **24 days till Italy**.
- Choose the big text and the small text separately: the phrase, the countdown, the event name or the date.
- Text fits the card's actual width, falling back to shorter forms (`24d till Italy`, `24d`) instead of cutting words off. One-row cards combine both lines.
- Optional progress bar that fills from a **Start date** helper, or over the last 30 days (adjustable).
- Press and hold to change the helper's date, or date and time, on the kiosk.
