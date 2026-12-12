# Timetable Desk · Course Timetable Assistant

Phase 2 design specification. Applies to all five planned screens.

## The visual idea

The reference puts a dark, three-dimensional garment against a flat, pale rectangle. Tall display lettering extends behind the silhouette. Tiny navigation, marginal annotations and a much larger lower caption establish three reading distances. The still background makes the single object feel tactile.

Use a forest-green tent calendar seen slightly from above. Give the cream page two folded corners, visible binding, a layered edge and a contact shadow. In Phase 6.5 the dates are real controls. A filled circle marks today in IST, an outline marks selection and dots mark recurring classes. Reserve space for a 1.25× expansion over 450ms. Pause the float while engaged and rotate only the loose page around the binding during the 720ms turn. Reduced motion retains all controls with immediate changes.

Set **Your Week.** on one baseline, with the calendar in the word space. Let the fold rise above the caps and fall below the baseline. Only the shadow may pass behind the letters. A date line above and a ruled summary below replace the reference’s marginal ornaments and clipped project carousel. No cycling text, imitation garment, carousel controls, background gradients or card grid.

## Wordmark

Set “Timetable” in upright Instrument Serif and “Desk” in its italic on the same baseline, separated by 0.18em. Align the left edge of the capital T with the first content column. Place “Course Timetable Assistant” beneath in spaced mono capitals. Keep 16px clear space on both sides. The accessible name remains “Timetable Desk”. Use live text throughout. The period belongs to the hero title only.

## Colour and contrast

| Role | Hex | Use |
| --- | --- | --- |
| Paper | #F2F1ED | Page canvas |
| Recess | #E8E7E3 | Hero plane and selected row wash |
| Ink | #1A1A1A | Headings and body |
| Graphite | #606060 | Supporting copy, labels and input outlines |
| Forest | #263C32 | Primary action, active navigation, focus, calendar |
| Rule | #D1D0CB | Decorative 1px separators |
| Surface | #FAF9F6 | Fields and text on forest |
| Success | #315D46 | Saved and successful status text |
| Error | #A33932 | Invalid field and failure text |

Calculated contrast using linearised sRGB relative luminance, rounded to two decimals. Target at least 4.5 to 1 for all text and 3 to 1 for essential control boundaries.

| Foreground | Paper | Recess | Surface |
| --- | ---: | ---: | ---: |
| Ink | 15.40 | 14.06 | 16.53 |
| Graphite | 5.56 | 5.08 | 5.97 |
| Forest | 10.47 | 9.56 | 11.24 |
| Success | 6.67 | 6.09 | 7.16 |
| Error | 5.83 | 5.32 | 6.26 |

Surface on forest gives 11.24 to 1. Rules reach only 1.25–1.47 to 1, so use graphite for required field edges. Never lower opacity on essential text. Pair every colour cue with words, weight or an underline.

## Typography

Local licensed WOFF2 if available, with swap rendering. Serif falls back to Georgia, Times New Roman, serif. Inter falls back to system-ui, Arial, sans-serif. IBM Plex Mono falls back to Consolas, monospace. Recheck wrapping with fallback fonts. Use tabular numbers for times.

| Role | Family | Desktop / tablet / phone px | Weight | Tracking em | Line height |
| --- | --- | --- | ---: | ---: | ---: |
| Hero h1 | Instrument Serif | 144 / 104 / 64 | 400 | −0.035 | 1.02 |
| Interior h1 | Instrument Serif | 80 / 64 / 48 | 400 | −0.025 | 1.06 |
| Section h2 and totals | Instrument Serif | 40 / 36 / 32 | 400 | −0.015 | 1.15 |
| Wordmark | Instrument Serif | 28 / 26 / 24 | 400 | −0.02 | 1.1 |
| Answer lead and question | Inter | 22 / 20 / 18 | 500 | −0.01 | 1.4 |
| Body and inputs | Inter | 16 / 16 / 16 | 400 | 0 | 1.5 |
| Actions | Inter | 16 / 16 / 16 | 600 | 0 | 1.25 |
| Secondary text | Inter | 14 / 14 / 14 | 400 | 0 | 1.5 |
| Codes and times | IBM Plex Mono | 14 / 14 / 14 | 500 | 0 | 1.5 |
| Navigation and metadata | IBM Plex Mono | 12 / 12 / 12 | 500 | +0.08 | 1.5 |

Use rem equivalents at a 16px base and fluid clamp sizing between display targets. Allow zoom and line wrapping. Reserve uppercase for short labels and codes. Keep prose within 68 characters per line where practical.

## Layout and interaction

- Use an 8px unit. Use 8 for label gaps, 16 for field groups, 24 for gutters, 32 for related blocks, 48 for section breaks and 80 for hero breathing room.
- At 1120px and up, centre a 1280px maximum canvas with 64px minimum margins and 12 columns. At 720–1119 use eight columns, 32px margins and 16px gutters. Below 720 use four columns, 16px margins and 16px gutters. Full-width rules share the content edges.
- Keep square rows and 1px rules. Use soft shadows for calendar depth, ivory statistic tiles and interactive elevation. Reserve arrows for tiles that open a schedule.
- Aim for 48px controls and at least 44px touch targets. Primary buttons use forest with surface text and 24px side padding. Hover changes forest to ink. Secondary actions use underlined forest text. Keep a visible 2px focus outline with 3px offset and a contrasting gap on dark controls.
- Keep the active underline visible. Grow other navigation underlines from the centre on hover. Zoom and compress controls using transforms to preserve neighbouring positions. No information requires hover.
- On route changes, fade and lift content over 360ms. Stagger Overview tiles by 95ms and count to SQLite totals over 520ms. The calendar floats 8px over a six-second cycle with pointer tilt and a pause control. Keep the IST clock independent of motion. Only a date or upcoming class boundary needs a schedule refresh.
- Under prefers-reduced-motion, remove custom transitions, transforms and entrance effects. Keep content visible by default, even with CSS or fonts unavailable. Test native focus, motion and feedback separately.
