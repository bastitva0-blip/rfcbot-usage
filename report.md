# rfcbot command usage in rust-lang

Generated 2026-12-14 from 9097 command lines in 3938 issues/PRs.

## Overview

| Command | Uses (all time) | Uses since 2025 | People since 2025 | First used | Last used |
|---|---|---|---|---|---|
| `fcp merge` | 4045 | 1135 | 66 | 2016-09-12 | 2026-12-14 |
| `fcp close` | 298 | 34 | 14 | 2016-10-05 | 2026-10-27 |
| `fcp postpone` | 103 | 0 | 0 | 2016-12-07 | 2024-07-30 |
| `fcp cancel` | 466 | 154 | 36 | 2016-10-04 | 2026-12-08 |
| `reviewed` | 1675 | 716 | 33 | 2016-10-05 | 2026-12-14 |
| `concern` | 1371 | 374 | 48 | 2016-09-14 | 2026-12-14 |
| `resolve` | 976 | 298 | 38 | 2016-10-03 | 2026-11-23 |
| `poll` | 87 | 18 | 6 | 2018-05-31 | 2026-10-21 |
| `f? (feedback request)` | 2 | 0 | 0 | 2020-10-06 | 2022-04-21 |
| `unrecognised` | 74 | 17 | 9 | 2016-09-29 | 2026-09-09 |

## Uses per year

| Year | `fcp merge` | `fcp close` | `fcp postpone` | `fcp cancel` | `reviewed` | `concern` | `resolve` | `poll` | `f? (feedback request)` | `unrecognised` |
|---|---|---|---|---|---|---|---|---|---|---|
| 2016 | 90 | 20 | 3 | 7 | 26 | 25 | 9 | 0 | 0 | 3 |
| 2017 | 251 | 37 | 33 | 25 | 89 | 58 | 39 | 0 | 0 | 8 |
| 2018 | 351 | 52 | 26 | 22 | 62 | 186 | 117 | 25 | 0 | 12 |
| 2019 | 242 | 16 | 12 | 21 | 81 | 109 | 77 | 9 | 0 | 4 |
| 2020 | 299 | 29 | 4 | 20 | 78 | 66 | 50 | 3 | 1 | 5 |
| 2021 | 329 | 32 | 13 | 38 | 71 | 99 | 79 | 5 | 0 | 2 |
| 2022 | 363 | 22 | 1 | 51 | 94 | 126 | 93 | 3 | 1 | 5 |
| 2023 | 439 | 36 | 4 | 53 | 144 | 159 | 97 | 7 | 0 | 9 |
| 2024 | 546 | 20 | 7 | 75 | 314 | 169 | 117 | 17 | 0 | 9 |
| 2025 | 540 | 21 | 0 | 84 | 338 | 195 | 161 | 11 | 0 | 11 |
| 2026 | 595 | 13 | 0 | 70 | 378 | 179 | 137 | 7 | 0 | 6 |

## Most active repos (last 2 years)

| Repo | All commands | merge | reviewed | concern | resolve | poll |
|---|---|---|---|---|---|---|
| rust-lang/rust | 1907 | 827 | 553 | 206 | 151 | 15 |
| rust-lang/rfcs | 245 | 66 | 52 | 54 | 49 | 0 |
| rust-lang/leadership-council | 155 | 77 | 41 | 16 | 13 | 1 |
| rust-lang/compiler-team | 136 | 16 | 3 | 60 | 56 | 0 |
| rust-lang/cargo | 110 | 73 | 7 | 15 | 11 | 0 |
| rust-lang/reference | 68 | 17 | 45 | 3 | 2 | 0 |
| rust-lang/unsafe-code-guidelines | 27 | 17 | 1 | 4 | 1 | 0 |
| rust-lang/lang-team | 27 | 11 | 6 | 4 | 3 | 2 |
| rust-lang/mdBook | 22 | 12 | 2 | 1 | 1 | 0 |
| rust-lang/rust-forge | 19 | 5 | 2 | 6 | 6 | 0 |
| rust-lang/stdarch | 10 | 5 | 3 | 1 | 0 | 0 |
| rust-lang/style-team | 6 | 1 | 1 | 1 | 2 | 0 |

## Reviews: checkbox vs command

rfcbot also accepts a review when a team member ticks their box in rfcbot's status comment (see `update_poll_response_status` and the FCP equivalent in `src/github/nag.rs`). This compares ticked boxes in the latest status comment of each thread with explicit `@rfcbot reviewed` commands.

| Year | Threads with an rfcbot status comment | Members ticked | `@rfcbot reviewed` commands | Ticked without a command (approx.) |
|---|---|---|---|---|
| 2016 | 45 | 283 | 17 | 94% |
| 2017 | 275 | 1799 | 83 | 95% |
| 2018 | 377 | 2559 | 69 | 97% |
| 2019 | 254 | 1648 | 76 | 95% |
| 2020 | 299 | 1537 | 76 | 95% |
| 2021 | 339 | 1691 | 70 | 96% |
| 2022 | 329 | 1589 | 97 | 94% |
| 2023 | 420 | 2140 | 152 | 93% |
| 2024 | 491 | 2407 | 294 | 88% |
| 2025 | 460 | 2128 | 361 | 83% |
| 2026 | 489 | 2338 | 359 | 85% |

## How each command is written

| Command | Written as | Times |
|---|---|---|
| `fcp merge` | `fcp merge` | 2815 |
| `reviewed` | `reviewed` | 1619 |
| `concern` | `concern` | 1351 |
| `fcp merge` | `merge` | 1223 |
| `resolve` | `resolve` | 749 |
| `fcp cancel` | `fcp cancel` | 256 |
| `fcp close` | `fcp close` | 217 |
| `resolve` | `resolved` | 215 |
| `fcp cancel` | `cancel` | 209 |
| `poll` | `poll` | 82 |
| `fcp close` | `close` | 81 |
| `fcp postpone` | `fcp postpone` | 77 |
| `reviewed` | `fcp reviewed` | 46 |
| `fcp postpone` | `postpone` | 26 |
| `concern` | `fcp concern` | 19 |
| `reviewed` | `review` | 10 |
| `resolve` | `fcp resolve` | 8 |
| `fcp merge` | `pr merge` | 7 |
| `poll` | `ask` | 5 |
| `resolve` | `fcp resolved` | 3 |
| `f? (feedback request)` | `f?` | 2 |
| `concern` | `concerns` | 1 |
| `fcp cancel` | `canceled` | 1 |
| `resolve` | `resolves` | 1 |

## Lines rfcbot would not recognise

| First word after @rfcbot | Times |
|---|---|
| `ping` | 14 |
| `rfc` | 4 |
| `approve` | 3 |
| `fcp start` | 2 |
| `approved` | 2 |
| `claim` | 2 |
| `second` | 2 |
| `abort` | 2 |
| `fcp` | 2 |
| `author` | 2 |
| `concert` | 1 |
| `concern:` | 1 |
| `I` | 1 |
| `Are` | 1 |
| `you` | 1 |

## Method and limits

- Threads found with GitHub search (`org:<org> rfcbot in:comments`), month by month, then every issue comment downloaded.
- A command is a comment line starting with `@rfcbot` or `@rust-rfcbot`, parsed the same way as `src/github/command.rs` in rfcbot-rs.
- Only issue/PR conversation comments are read; PR review comments and review bodies are not.
- Comments are read as they are today, so edited or deleted comments show their latest state.
- Comments by bot accounts are skipped when counting commands.
- Checkbox reviews are estimated per thread from rfcbot's latest status comment; members who are ticked automatically (e.g. the proposer) make the estimate a little high.
