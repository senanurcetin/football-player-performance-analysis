# NEXUSENA Power BI design system

**CURRENT VISUAL REFERENCES (27 October):** [Real nine-page montage](assets/screenshots/NEXUSENA_Football_Page_Gallery.png) and [individual screenshot gallery](assets/screenshots/README.md) reflect the latest user-visible NEXUSENA midnight palette, navigation, and report typography. Value axes and tooltip currency/percentage format issues identified on pages 06 and both hidden tooltips remain open; do not standardize the incorrect M% units.


> **Current evidence (17 October 2026).** [Actual Power BI Desktop screenshots](assets/screenshots/README.md) document nine presentation pages. Remaining refresh, detail interaction and signoff blockers are in [Project status](PROJECT_STATUS.md). Historical implementation notes below retain their original chronology.

The visual target is the NEXUSENA portfolio artwork in `nexus-web-v2/public/project-previews/football-player-performance-analysis-artwork.svg`. This is a **design reference, not a report screenshot**.

| Role | Color |
|---|---|
| Shell / deep navy | `#071829` |
| Hero / panel navy | `#091E33` |
| Slate typography | `#122942` |
| Light panel / tooltip supporting surfaces | `#EAF1FA` / `#FFFFFF` |
| Primary data blue | `#4EA8FF` |
| Secondary lavender | `#8F9BFF` |
| Positive emphasis (blue, not green) | `#487FD8` |
| Warning / risk | `#F6B95F` / `#F27E90` |

No fluorescent green or green/teal should be used in the palette. Keep the semantic meaning of data and preserve existing KPI and DAX logic. The report still connects to Google BigQuery; recoloring does not supply data. Nine genuine Desktop page captures now exist; new screenshots must still be source-checked and reviewed.

The Power BI report includes native graphics that may have their own explicit fill/font formatting; change those per-visual settings separately and check dark/light contrast in Power BI Desktop.

## Governed native-report source and accessibility rules

This design system retains the useful, non-productization source rules from the superseded product/portfolio handoff documents:

- **Canonical editable source** is `powerbi/workspace/FootballPlayerAnalysis/FootballPlayerAnalysis.pbip`, connected through `GoogleBigQuery.Database` to governed football marts. A separately stored `powerbi/offline-demo` PBIP uses **synthetic fixture data** and must remain visibly distinguished; never substitute demo values or screenshots for historical production evidence.
- Preserve the **13 native PBIR pages** (nine presentation, two player drillthrough and two tooltip) and their existing fields, DAX, filters, navigation and resource-package references when changing visual styling. Keep analytics headings, tooltips and selected-player details in English; preserve clear metric denominators, units and non-null handling.
- The production source includes the registered transparent **NEXUSENA** wordmark resource `NEXUSENA_Official_Transparent_Logo.png`; do not replace it with an inferred/recreated logo. Verify resource registration and readable scaling via `scripts/check_powerbi_portfolio.py` and actual Desktop visual review.
- Use the defined navy/blue/cyan/lavender palette with readable contrast, descriptive alt text, no clipped plots, and no claim of causal effects from descriptive transfer comparisons. Model valuations are estimates, not realized transfer prices.
- **Static tests are not Desktop acceptance.** The [visual QA matrix](POWER_BI_VISUAL_QA.md), [dated screenshot/KPI audit](POWER_BI_HISTORICAL_VALUE_AUDIT_20261018.md), and [canonical project status](PROJECT_STATUS.md) independently record what was and was not verified.

## Current PBIR canvas contract (13 October 2026)

The **current** editable PBIR uses a unified NEXUSENA dark background for the nine analytics and drillthrough pages. Home and Closing use the deeper hero navy. The two compact, hidden tooltip pages are **not** normal report tabs; the current PBIR canvas table below records **dark `#091E33` backgrounds**, not the earlier pale experimental design. Prior pastel full-page designs are historical and must not be described as the present source.

This table describes the actual `Report/definition/pages/*/page.json` backgrounds in **both** editions; `offline-demo` now uses the same clean page-tab names as production, but retains an explicit, readable synthetic-data disclosure on every full-size page. The two contextual tooltips are bound to these clearly disclosed synthetic parent pages. There is no implied production-data provenance.

<!-- CURRENT_PBIR_CANVASES_START -->
| PBIR page ID | Page | Surface | Current background |
| --- | --- | --- | --- |
| `5cb4db7e746975558322` | Home | Hero | `#071829` |
| `d2bc1e6a078c5c5b125c` | Player Performance Analysis | Analytics | `#091E33` |
| `24c53960ddc19662d824` | Player Segmentation | Analytics | `#091E33` |
| `25f58efd2bb140e62be9` | Club & League Analysis | Analytics | `#091E33` |
| `4c63ad904b1db6e0d156` | Transfer Success Analysis (365d) | Analytics | `#091E33` |
| `292e3d92e92693c05047` | Transfer & Market Value Analysis | Analytics | `#091E33` |
| `1f4c5c8000149b2e2be8` | Player Market Value Prediction | Analytics | `#091E33` |
| `MLModelPerformance` | ML Model Reliability | Analytics | `#091E33` |
| `c83db10673c28e3346ae` | Closing | Hero | `#071829` |
| `91edaa93bbbdbbc8e854` | Player Transfer Detail | Hidden drillthrough | `#091E33` |
| `MLPlayerDetail` | Player Prediction Detail | Hidden drillthrough | `#091E33` |
| `tooltip_transfer_p011` | Tooltip Transfer | Hidden tooltip (560×320) | `#091E33` |
| `tooltip_pred_p012` | Tooltip Prediction | Hidden tooltip (560×320) | `#091E33` |
<!-- CURRENT_PBIR_CANVASES_END -->

Individual visual surfaces and chart layouts remain deliberately asymmetric; unified **page** backgrounds do not mean identical dashboards. Native chart panels use integrated NEXUSENA graphite surfaces with light accessible labels under the current V3 fallback theme; existing per-visual styles may override that default. The blue/cyan/lavender data palette is controlled by the registered theme **and** per-visual overrides; verify both at 100% zoom in Desktop. This is source-level documentation, not evidence of a successful render or data refresh.

## One current presentation, no redundant asset mirrors (13 October 2026)

- The current presentation is the **single editable PBIR report**, with two intentional source variants: `workspace` (BigQuery) and `offline-demo` (deterministic synthetic fixtures). Neither variant is a legacy slide deck.
- Home and Closing use a consistent navy editorial treatment, with distinct headlines (`THE GAME, IN DATA.` / `EVIDENCE DRIVES DECISIONS.`). Home navigation is typographic rather than decorative emoji buttons; all Power BI page-navigation references remain intact.
- The nine analytics/drillthrough pages share the NEXUSENA `#091E33` page canvas while retaining differentiated native chart layouts; the two contextual tooltip pages use the **dark `#091E33`** background shown in the source contract above.
- Seven duplicate PNG resources in each variant's *project-root* `StaticResources/RegisteredResources` folder were byte-identical to their correctly registered copies under `Report/StaticResources/RegisteredResources`. The **14 redundant mirrors (18,263,794 bytes in tracked file sizes)** have been deleted; the seven assets still referenced in the registered PBIR resource package are retained in both variants.
- Historical green Power BI galleries and superseded editorial cover illustrations remain excluded from this repository. **Do not add separate PDF/PPTX exports or replacement mockup PNGs** solely to represent this source report.

These statements are based on Git trees, SHA equivalence and PBIR JSON inspection. **Engine-level validation remains required** before claiming the report can be opened and refreshed in Power BI Desktop, before deleting further registered assets, or before publishing current screenshots.

## Versioned, report-wide implementation

The current source theme is `Report/StaticResources/RegisteredResources/NEXUSENAMidnight-20261012-v2.json`, registered in `Report/definition/report.json` in **both** the workspace and offline-demo reports. It defines standard visual-title typography, white content panels and subtle blue borders for 13 native visual types. It is a fallback: explicit `visual.json` formatting can take precedence, so further hardcoded color sweeps and Desktop contrast checks remain required.

The 11 full-size pages use 1280 × 720 layouts. The two report-page tooltips are registered as hidden 560 × 320 `ActualSize` pages because their existing charts are laid out across that width. Tooltip pages are not normal report navigation destinations. All meaningful demo screenshots must include an explicit synthetic-data indicator.

At least 36 primary chart/KPI objects per report edition now have descriptive `visual.visualContainerObjects.general[].properties.altText`, including both tooltips. Static alt text describes metrics and filters rather than invented current statistics; it cannot substitute for a rendered screen-reader/keyboard test.

For page-level delivery progress, check [the all-dashboard development plan](archive/powerbi/POWER_BI_ALL_DASHBOARDS_PLAN.md), then [the render/refresh acceptance gate](POWER_BI_VISUAL_QA.md). A source-level theme commit is **not** evidence of a visually passed Power BI Desktop report.

## Canonical NEXUSENA logo in editable Football Power BI (13 October 2026)

The **original** `nexus-web-v2/public/nexusena-logo-canva.png` has been transferred
byte-for-byte to the Football repository; its original Git blob SHA is
`e8a72df6f117ef1cbcc0002e28395b50cc752c74`.
The destination resource is `Report/StaticResources/RegisteredResources/nexusena-brand-original-20261013.png`,
registered as an `Image` in **both** production and synthetic report manifests.
It is not a newly generated or imitation logo.

Eleven full-size pages (nine user-visible and two hidden drillthroughs) have
one NEXUSENA `image` visual each using a PBIR `ResourcePackageItem` expression,
rather than a remote URL or flattened screenshot. Home/Closing place it as
editorial hero art; the seven analytics pages keep it in the 72px navy
masthead; drillthrough pages carry a smaller logo.

**Source constraints:** All images are editable native PBIR visuals.
No model queries, relationships, DAX or PageNavigation links are modified.
Home text widths and three analytic headings reserve space for the logo;
the logo must not cover analytic charts or demo provenance watermarks.

**Local QA:** `python -m unittest discover -s tests -p 'test_powerbi_nexusena_logo.py'`.
Static validation checks image SHA, resource registration, references and bounds.
A real Power BI Desktop open/refresh is still required to validate image
rendering, small-logo legibility and visual contrast before portfolio use.

## Screenshot-driven interaction and chart polish — October 2026

The seven Home links now form one scan-friendly 01–07 list with distinct
hover/selected treatment and a native route to **ML Model Reliability**, which
was missing from the previous six-link Home list. They retain native Power BI
page-navigation semantics and accessible alternative text.

On the six core analytical pages, the existing **H/P/S/C/T/V/M** rail remains
compact to preserve the full graph canvas. Each page now has a narrow footer
legend spelling out Home, Performance, Player Segments, Clubs, Transfer
Outcomes, Transfer Market, and Valuation. The rail and the key are designed
to work together; glyphs alone were insufficient for first-time users.

The eight native Segmentation and Club & League charts have explicit
business-facing axis labels rather than default query identifiers such as
`player_id` or `club_name`. The competition-goal breakdown uses horizontal
bars for side-by-side comparison rather than a same-hue donut. The
`fct_club_performance.win_rate` model column uses the `0.0%` display
format *only*: source data and aggregation remain unchanged.

**Proof boundary:** source tests can validate object types, destinations,
positions, fonts, chart bindings and semantic-model display formats. They
cannot establish pixel-level quality or Desktop behavior. Review screenshots
at 100% and verify navigation and percentage formatting before publication.

## Evidence table legibility — 13 October 2026

A source audit found the Transfer Market transaction table constrained to
**362px for seven columns**, despite free space between the 235px fee/value
composition and the filter sidebar. The transaction table now spans 615px
at x=355 with clear gutters; both bottom-row visuals end at y=690, four
pixels above the navigational footer. This retains every original table
projection, field ordering and filter context.

Player Valuation's prediction table uses concise, unit-aware column headings:
**Position**, **Prior (€)**, **Predicted (€)**, **Change (%)**,
**Lower (€)** and **Upper (€)**. The transfer table names its fee/value
comparison without exposing internal `*_tr` fields. The native charts and
tables on the Valuation bottom row likewise clear the footer at y=694.

These are real PBIR visual geometry and metadata changes, *not* screenshots
or new data models. Source test:
`python -m unittest discover -s tests -p 'test_powerbi_evidence_tables.py'`.
Power BI Desktop rendering, table horizontal scrolling and full-resolution
column clipping remain an independent **HOLD** criterion.

## NEXUSENA Desktop screenshot corrections — 13 October 2026

For compact page mastheads the registered `nexusena-wordmark-crop.svg` wraps the
**unmodified, byte-identical canonical PNG** in a centered viewBox crop. This
removes the oversized circular dark padding from the source artwork; the
underlying logo pixels are not redrawn. The original square PNG remains on
Home and Closing as hero artwork and in the resource manifest for provenance.

The nine analysis/detail pages use `#091E33` canvas, with `#071829` outspace;
Home/Closing retain `#071829` editorial navy. All 8 theme data colours have
been aligned with the restrained NEXUSENA blue/cyan/lavender palette. Primary
Performance KPI cards use navy `#102B47` surfaces, white values and pale labels
instead of translucent gray/maroon.

**SVG support must be verified with Power BI Desktop.** If it cannot load the
cropped embedded PNG SVG, restore the original PNG reference rather than
publishing a missing brand asset. This remains a Desktop acceptance gate.

## Integrated NEXUSENA signature system (13 October 2026)

The original brand artwork is no longer treated as a floating dashboard decoration. It is now a **small editorial signature**, integrated with native Power BI geometry:

- **Home/Closing:** dark signature plate (#020B16), 3px cyan entry rule, existing official cropped wordmark at original 535:255 proportions (Home 187x89; Closing 185x88), a short hairline divider, restrained overline, and an independent research-context line. The hero text starts after the signature; the mark is no longer a huge standalone element on the right.
- **Seven analytical pages:** unified 140x67 official wordmark, a near-black support plate and 2px blue vertical separator between the brand signature and page heading.
- **Two hidden drillthrough pages:** compact 128x61 official wordmark shifted clear of the Back action; original navigation and page context preserved.
- **Closing research rail:** quiet three-part typographic structure (Performance / Market Evidence / Model Quality), with no fake KPI numbers or decorative dashboard screenshot.

The canonical original PNG and pre-existing cropped SVG remain registered and byte-for-byte unchanged. No substitute logo assets, altered letterforms, new reports, query changes, or false model-performance indicators have been introduced. Both production and offline synthetic PBIR editions retain the same editable native brand elements. Distinct honest synthetic-data disclosures remain intact.

**Acceptance is still separate from source integrity:** verify actual Desktop image crop, letterspacing, colors, clickable links, 100% zoom, screen reader focus and data refresh before release. Hosted CircleCI remains opt-in and deferred until those acceptance checks are complete.
