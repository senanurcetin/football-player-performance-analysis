# NEXUSENA Football Intelligence — Workintech accepted source (28 October 2026)

This is the versioned PBIP source. Before the December 2026 rename to NEXUSENA, which changed the registered logo, the theme name, the logo alt text, one Home text line and the BigQuery dataset names, it corresponded byte-for-byte to the 34-BigQuery-source model promoted to the owner's existing Documents/NEXUS-Football-PBI path on 28 October 2026 after the owner reported successful testing.

**Open:** [FootballPlayerAnalysis.pbip](FootballPlayerAnalysis/FootballPlayerAnalysis.pbip)

**Model:** 34 BigQuery source tables (31 governed and three additional unique), 85 TMDL relationships, 77 TMDL table files, 13 report pages and 308 visuals. The 31 duplicated imports and 40 redundant automatic date tables were removed from the earlier 65-source edition in an isolated QA process. The nine unique business relationships were retained and mapped to governed endpoints.

**Fix of 30 December 2026:** Power BI Desktop refused to open this edition because two inactive relationships were stored a second time with the ends swapped (scoring and current predictions on `scoring_row_key`; feature importance and feature drift on `feature`). The two mirrored copies were removed, so the model has 85 relationships instead of the 87 named in the 28 October records. Three imports (`dim_national_teams`, `fct_player_match_performance`, `fct_player_rolling_form`) now use the same BigQuery connection options as the other 31. A working copy with exactly these changes opened and refreshed in Desktop on 30 December.

**Dataset names, 30 December 2026:** The model reads `nexusena_football_mart` and `nexusena_football_ml`. They are copies of the `nexus_football_*` datasets named when this edition was accepted, because BigQuery cannot rename a dataset. All 67 tables and views match in type, row count and size. The model with the new names refreshed all 34 imports in Power BI Desktop without an error; not every page was compared.

**Acceptance:** The owner confirmed the tested report worked. The on-disk promotion was byte-verified and reversible; no post-cutover Power BI Desktop runtime test was independently performed by the assistant. No additional screenshots were requested.

**Rollback:** The previous active PBIP, including its original local model cache, is retained under C:\Users\MONSTER\Documents\NEXUS-Football-PBI\Backups\FootballPlayerAnalysis-pre-dedup-acceptance-20261028-010708-743756.

**Full evidence:** [28 October production source promotion](../../docs/WORKINTECH_PRODUCTION_PROMOTION_20261028.md) and [34-source static QA checks](../../docs/WORKINTECH_FULL_DEDUP_QA_20261028.md).

The older version is preserved in [workintech-20261027](../workintech-20261027/FootballPlayerAnalysis/FootballPlayerAnalysis.pbip). This report source contains no Google service account credentials or local binary model cache. Power BI Service publication, scheduled refresh and commercial data-quality approval are separate operational gates.
