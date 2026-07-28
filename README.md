# Coe College REU — Summer Research Talk (2026)

A self-contained HTML slide deck for a 10-minute summer research talk, covering
three threads: the MACRO Summer Program, GEANT4 simulation of the RADiCAL
calorimeter, and preparation of the ~25-year archive from the **Robert L. Mutel
Telescope (RLMT)** — the robotic 0.51 m reflector at Winer Observatory, Arizona,
operated by the MACRO Consortium (Coe College, Macalester, Augustana, Knox, and
the University of Iowa).

**▶ [Open the deck](https://rubenprz18.github.io/COE_REU_2026/)**

> This is a working draft. Figure placeholders are in place for images that have
> not been added yet.

---

## Presenting

Open `index.html` in any browser — no build step, no dependencies, no network
access required. Press `F` for fullscreen.

| Key | Action |
|---|---|
| `→` `Space` `PageDown` | Next slide |
| `←` `PageUp` | Previous slide |
| `Home` / `End` | First / last slide |
| `F` | Toggle fullscreen |
| `N` | Toggle speaker notes |
| `R` | Restart the current slide's timer |
| `P` | Pause / resume the timer |

You can also click — right side of the screen advances, left side goes back.

## The timer

Each slide carries its own countdown, which restarts when you navigate to it.
The title slide has no timer; the remaining twelve total **exactly 10 minutes**.

The timer turns amber with 5 seconds left, then flips to crimson and counts
*upward* past zero (`+0:18`) so you can see how far over you ran rather than
just knowing that you did.

| # | Slide | Time |
|---|---|---|
| 1 | Title | — |
| 2 | Roadmap | 0:30 |
| 3 | MACRO Summer Program | 0:55 |
| 4 | NRAO access | 0:50 |
| 5 | VLA data analysis | 1:00 |
| 6 | Light curve analysis | 1:00 |
| 7 | RADiCAL — what it is | 0:55 |
| 8 | Simulating it in GEANT4 | 1:05 |
| 9 | What the simulation shows | 0:55 |
| 10 | Robert L. Mutel Telescope | 0:55 |
| 11 | Data preparation | 0:50 |
| 12 | Summary & next steps | 0:45 |
| 13 | Acknowledgments | 0:20 |

**Total: 10:00**

## Adding figures

Every slide has a placeholder box describing the figure it expects. Replace the
`<div class="fig">…</div>` block with an `<img>`:

```html
<img src="figures/light-curve.png" alt="Light curve of the target">
```

Dark placeholders (`class="fig"`) sit on content slides; light ones
(`class="fig light"`) are used where a plot or screenshot reads better on white.

## Styling

Coe College brand colours, defined as CSS variables at the top of `index.html`:

| Variable | Hex |
|---|---|
| `--crimson` | `#880011` |
| `--gold` | `#d3902f` |
| `--lightgold` | `#DAA252` |
| `--ink` | `#2B0509` |

Text scales with `vmin` units, so the deck adapts to any projector or screen
without a rebuild.

---

Companion to [COE_REU_TEMPLATE](https://github.com/rubenprz18/COE_REU_TEMPLATE),
the LaTeX report template for the same program.
