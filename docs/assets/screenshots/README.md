# NEXUSENA Football — genuine Power BI Desktop page gallery

**Capture versus current source:** These 13 PNGs were exported from Power BI Desktop on 30 December 2026, after the NEXUSENA rename and a BigQuery refresh. They are not retouched. They come from a temporary working copy of the [28 October PBIP](../../../powerbi/workintech-20261028/README.md) that differs from the versioned source in three ways: two duplicate inactive relationships were removed because Desktop refused to open the model with them, three tables received the BigQuery connection options the other 31 already use, and the four hidden pages were made visible for the export. The first two changes were applied to the versioned source afterwards. See the [capture manifest](capture_manifest.json).


**Latest capture: 30 December 2026.** The images show the real Workintech-connected report, not fabricated diagrams, an offline synthetic demo, or a current live football feed. The earlier 27 October captures with the former logo remain in Git history.

![30 December 2026 nine-page NEXUSENA Power BI gallery](NEXUSENA_Football_Page_Gallery.png)

## Nine presentation pages

| # | Page | Desktop export PNG | Presentation copy |
| --- | --- | --- | --- |
| 01 | Home / Football Decoded | [Original](production/01_home.png) | [PNG](portfolio/01_home.png) |
| 02 | Player Performance Analysis | [Original](production/02_player_performance.png) | [PNG](portfolio/02_player_performance.png) |
| 03 | Player Segmentation | [Original](production/03_player_segmentation.png) | [PNG](portfolio/03_player_segmentation.png) |
| 04 | Club & League Analysis | [Original](production/04_club_league.png) | [PNG](portfolio/04_club_league.png) |
| 05 | Observed Transfer Outcomes / 365 Days | [Original](production/05_transfer_success.png) | [PNG](portfolio/05_transfer_success.png) |
| 06 | Transfer & Market Value Analysis | [Original](production/06_transfer_market.png) | [PNG](portfolio/06_transfer_market.png) |
| 07 | Player Market Value Prediction | [Original](production/07_market_value_prediction.png) | [PNG](portfolio/07_market_value_prediction.png) |
| 08 | ML Model Reliability | [Original](production/08_ml_reliability.png) | [PNG](portfolio/08_ml_reliability.png) |
| 09 | Closing / From Evidence to Decisions | [Original](production/09_closing.png) | [PNG](portfolio/09_closing.png) |

The portfolio and production PNGs are byte-identical for the nine main pages; no numbers were repainted or simulated. The contact-sheet gallery scales screenshots for navigation and is not evidence of additional validation.

## Technical and hidden report pages (not approved as release hero images)

- [10 — Player Transfer Detail](production/10_transfer_detail.png). Opened without selecting a player: the empty cards are a legitimate contextual state, not a successful selected-player drillthrough test.
- [11 — Player Market Value Prediction Detail](production/11_prediction_detail.png). Also captured in the unselected-player state.
- [12 — Transfer / fee vs value tooltip](internal/12_tooltip_transfer.png). Small hidden tooltip; the image still shows the old currency format.
- [13 — Model / player valuation tooltip](internal/13_tooltip_prediction.png). Small hidden tooltip; the image still shows the old currency format.

## Provenance, checks and limitations

- Method: Power BI Desktop, File > Export > Export to PDF, on 30 December 2026; each PDF page was rendered to PNG and cropped to the report page.
- The eleven full pages are 2560 × 1440 pixels. The two hidden tooltip images are 1120 × 640 pixels. Different dimensions are expected.
- The [capture manifest](capture_manifest.json) records **the source page, exact pixel size, SHA-256 hash, page identity, source edition and known visible defects of all 13 images**.
- Run: python scripts/verify_dashboard_screenshots.py. This checks source hashes, portfolio identity, expected page counts and local README links.
- Regenerate the overview gallery on Windows using scripts/build_dashboard_gallery.ps1; it reads the original PNGs without altering their pixels.
- The earlier 17 October screenshots were backed up outside the source tree in the local recovery folder. Git history also retains previous versions.
- These images show real imported Power BI Desktop data. They do **not** establish up-to-the-minute event freshness, the correctness of every KPI, selected-player navigation, Service scheduled refresh, or final external-publication approval.

**Visible known issues on 30 December:** unscaled currency in both tooltips (the format was corrected in the source after the export and has not been checked in Power BI Desktop yet), truncated table and donut-legend text, a small white text box on the closing page, and unselected-player placeholders. The incorrect M% scale on page 06, seen on 27 October, no longer appears. See the [27 October execution and release record](../../WORKINTECH_STATUS_AND_VISUAL_RELEASE_20261027.md) for the history.
