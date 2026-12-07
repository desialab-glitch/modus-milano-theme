# Guam perf log

Theme: Eurus · Guam · In lavorazione (gid://shopify/OnlineStoreTheme/198084034886), role UNPUBLISHED on 2026-12-07.

## baseline (2026-12-07)

Label: baseline. URL: https://guam2026.myshopify.com/?preview_theme_id=198084034886, mobile 412x823, CPU 4x, 3 runs.

| run | dom | recalc_ms | recalc_n | layout_ms | script_ms | task_ms |
|---|---|---|---|---|---|---|
| 1 | 4440 | 9781 | 148 | 241 | 2134 | 17231 |
| 2 | 4442 | 10242 | 137 | 234 | 2300 | 16892 |
| 3 | 4441 | 8491 | 132 | 214 | 1720 | 14723 |
| **median** | 4441 | **9781** | 137 | **234** | **2134** | **16892** |

Target for prompt 1: recalc_ms median under about 4890.
Note: the script was run from a copy with executable_path set to the preinstalled Chromium (logic unchanged).

## Live checksums (MD5, size in bytes), 2026-12-07

| File | checksumMd5 | size |
|---|---|---|
| assets/guam-epilogue.css | e9993d1449d83beb62adbe7573a34c48 | 202148 |
| assets/guam-navigation.js | 8a14a9738e34bc168d4ffd90174c0637 | 34425 |
| assets/guam-bundle-ux.js | a2fdc21538c2bd62bd064bbd54f72792 | 9802 |
| assets/search-prompts.js | d1530af0deb2b2fdd9d163162fe51cd4 | 3617 |
| assets/vendors.js | c338f80bd517337d3a38f051b4cf048a | 42279 |
| snippets/guam-gtm.liquid | c08aec021dd5768e049fcfff222c20f8 | 2240 |
| layout/theme.liquid | 252c7496804f6edc0909a7b9a22c3f4e | 17414 |
| sections/guam-guida-extra.liquid | e69ce9923e176e6f8805c4e1c9d79833 | 11817 |

## Backup

backup-2026-12-07: NOT CREATED yet (see notes in chat).

## Prompt 1, category 3 (2026-12-07)

42 `.shopify-section:has(.guam-study-results)` replaced with `.shopify-section.shopify-section` (same specificity, no Liquid change). `:has(` count 110 -> 68.
Live checksum guam-epilogue.css after commit: b48b9aa96bb8d8de851b9527777f693d (201770 bytes).
Check: computed styles of all 30 elements in .guam-study-results identical with old vs new CSS at 390/820/1280 (0 diffs).
Perf medians: recalc_ms 10686, layout_ms 257, script_ms 2345, task_ms 17510 (within the ~2 s noise of baseline 9781).
