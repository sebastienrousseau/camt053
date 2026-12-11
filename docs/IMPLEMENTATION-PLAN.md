---
orphan: true
---

<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

<!--
Implementation plan, in the shape set by IMPLEMENTATION-PLAN-TEMPLATE.md
in sebastienrousseau/standards (one plan per product family, 14 sections,
fixed labels, the Engineering Scorecard and the REPO-STANDARD.md table).
The claude.ai artifact of the same title renders this file and is updated
in the same session.
-->

# camt053 - Plan

**The hygiene is mostly done but unreleased; the readiness check still reports a
deferred Swift rule as an error, and that, not new messages, stands between
camt053 and 10.**

This plan audits `sebastienrousseau/camt053` at `8f96129` on 2026-12-09 (tree at
0.0.27, PyPI and GitHub at 0.0.26 from 2026-11-09) and its five lockstep members
against plan 1 (2026-11-29: WP-S1 to WP-T1, D1 to D5, DM1 to DM6, F1 to F15),
which it replaces. The five engineering categories average 6.4 (plan 1's
thirteen categories, mapped, gave 6.0). Since plan 1, 20 pull requests across
the family cleared the core and `camt053-mcp` alerts, but none of the work is
released, `camt053-loader-mt942` carries 30 open filelock alerts, and every
readiness, version-matrix and site claim about the November 2026 cliff is
unchanged. The gap to 10 is a release, a dated-rule registry that follows Swift,
one classification table for all 42 bundled schemas, and gates that can fail.

| Field        | Value                                                                                                                 |
| ------------ | --------------------------------------------------------------------------------------------------------------------- |
| Status       | Accepted                                                                                                              |
| As of        | 2026-12-09                                                                                                            |
| Baseline     | `sebastienrousseau/camt053` at `8f96129`, release v0.0.26 (2026-11-09); tree at 0.0.27                                |
| Family       | camt053 (lead), camt053-loader-mt940, camt053-loader-mt942, camt053-lsp, camt053-mcp, camt053-writer-xlsx             |
| Owner        | Sebastien Rousseau                                                                                                    |
| Next review  | 2027-01-08, or when Swift publishes the revised structured-address date, or at the 0.0.28 release, whichever is first |
| Plan version | 2 (history in section 14)                                                                                             |
| View         | <https://claude.ai/artifact/F6MyDMoj1HTYG9bd4bSh8m>                                                                   |

**Key Figures**

| Figure                               | Value                                                                                                  | Source                                                                                         |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------- |
| Engineering average                  | 6.4 / 10, up from 6.0 on 2026-11-29 (plan 1's thirteen categories, mapped)                             | section 5, scored 2026-12-09                                                                   |
| Open Dependabot alerts in the family | 30, all in `camt053-loader-mt942` (filelock, 5 medium, 25 low); 14 on 2026-11-29, then in core and mcp | `gh api "repos/sebastienrousseau/<repo>/dependabot/alerts?state=open" --jq length`, 2026-12-09 |
| Pull requests merged since plan 1    | 20 across six members (core #221, #223, #225); 0 released                                              | `gh pr list --state merged --search "merged:>=2026-11-29"`, 2026-12-09                         |

**Engineering Scorecard**

| Category                      | Score   | Gap to 10 |
| ----------------------------- | ------- | --------- |
| Architecture and Features     | 6       | 4         |
| Performance and Resources     | 6       | 4         |
| Security and Supply Chain     | 7       | 3         |
| Verification and Reliability  | 7       | 3         |
| Product, DX and Observability | 6       | 4         |
| **Average**                   | **6.4** |           |

Scored by Claude on 2026-12-09 from the evidence below (was 5, n/a, 5, 8, 6 on
2026-11-29, mapped from plan 1's thirteen categories); not re-scored by the
maintainer.

## 1. Status

### Status on 2026-12-09

camt053 is at v0.0.26 (2026-11-09) on GitHub and PyPI in all six members. Every
`main` carries 0.0.27 work (14 to 21 commits ahead of v0.0.26), and the core's
CHANGELOG dates `[0.0.27]` 2026-12-06, but no member is tagged, so the core's
daily Suite Consistency job has failed on 2026-12-07, 08 and 09 ("tree is 0.0.27
but PyPI has 0.0.26"). Since plan 1, the soupsieve and opentelemetry-api alerts
are closed (core #221, #223, #225; mcp #174) and filelock is floored at 4.3.0 in
the core and `camt053-loader-mt942` (#223, #74), yet mt942 still shows 30 open
filelock alerts. None of plan 1's readiness, classification or gate work has
started: `check_cbpr_readiness` still returns an `error` for an
unstructured-only address, and camt053.com still says ".001.02 to .001.07:
Rejected post-cliff". Next: tag 0.0.27 across the family, then fix readiness in
0.0.28.

| Measure                    | Value                                                                                                                                                                                                                  | How It Was Measured                                                                                   |
| -------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| Release                    | v0.0.26, 2026-11-09T22:05:54Z, titled `camt053 0.0.26` (Highlights, What's Changed, Checksums); all six members at v0.0.26                                                                                             | `gh release view --json tagName,publishedAt,name` per member, 2026-12-09                              |
| Default branch CI          | `CI`, `Docs`, `CodeQL`, `Scorecard` success at `8f96129` (push run 47687606429, 2026-12-06); scheduled `Suite Consistency` failure on 2026-12-07, 08, 09 (run 48245939642); other five members green                   | `gh run list --branch main --limit 10`; `gh run view 48245939642 --log-failed`, 2026-12-09            |
| Open alerts                | Core: 0 Dependabot, 0 code scanning, 0 secret scanning. Family: 30 Dependabot in `camt053-loader-mt942` (filelock, `requirements/audit.txt`, 5 medium, 25 low), 0 elsewhere                                            | `gh api "repos/sebastienrousseau/<repo>/<kind>/alerts?state=open" --jq length`, 2026-12-09            |
| Open issues and PRs        | Core: 0 issues, 6 PRs (all Dependabot: #219, #226 to #230). Family: 0 issues, 20 PRs (19 Dependabot, lsp #140 by the owner)                                                                                            | `gh issue list`, `gh pr list`, 2026-12-09                                                             |
| OpenSSF Scorecard          | Core 8.3 (2026-12-07T04:34:16Z): Code-Review 0, Contributors 0, Branch-Protection 3, CII-Best-Practices 5, Signed-Releases 8, License 9, the rest 10. Members: mcp 8.3, lsp 8.4, mt940 8.6, mt942 8.6, writer-xlsx 8.6 | `curl -s https://api.securityscorecards.dev/projects/github.com/sebastienrousseau/<repo>`, 2026-12-09 |
| Coverage                   | 100%: 2,144 statements and 478 branches, 0 missed (`--cov-fail-under=100`)                                                                                                                                             | `make check` at `8f96129`, 2026-12-09                                                                 |
| Tests                      | 692 passed, 10 deselected (perf and stress markers) in 40.8 s                                                                                                                                                          | `make check`, 2026-12-09                                                                              |
| Native audit               | `pip-audit`: no known vulnerabilities in the Poetry environment, `requirements/docs.txt`, `audit.txt`, `build.txt`                                                                                                     | `poetry run pip-audit`; `pip-audit -r <file> --no-deps --disable-pip`, 2026-12-09                     |
| Unreleased on `main`       | core 19, mcp 21, lsp 18, mt942 17, mt940 14, writer-xlsx 14 commits ahead of v0.0.26                                                                                                                                   | `gh api repos/sebastienrousseau/<repo>/compare/v0.0.26...main --jq .ahead_by`, 2026-12-09             |
| PyPI downloads, last month | core 5,302; mt940 689; mt942 639; mcp 530; writer-xlsx 294; lsp 291                                                                                                                                                    | pypistats.org recent API, 2026-12-09                                                                  |

| Item                                                                                            | State              | Evidence                                                                                                                     | What Is Left                                                                                  |
| ----------------------------------------------------------------------------------------------- | ------------------ | ---------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| P0.1 Close the alerts and dependency PRs (WP-S1)                                                | Partial            | Core #221 (soupsieve floor 4.1.1), #223 (filelock floor 4.3.0), #225 (folded Dependabot); mcp #174; 0 alerts in five members | mt942's 30 filelock alerts; 20 open PRs; cryptography `<51` blocks #228 (F20)                 |
| P0.2 Release 0.0.27 across the family (WP-S1, part)                                             | Next               | CHANGELOG `[0.0.27] - 2026-12-06`; no tag; Suite Consistency red (F16)                                                       | Tag in family order; D6                                                                       |
| P0.3 Readiness check follows the deferral (WP-R1)                                               | Open               | `cbpr_readiness.py:55` still `CBPR_CUTOVER_DATE = "2026-11-16"`; `:259` severity `error`                                     | The whole item                                                                                |
| P0.4 Docs and camt053.com on the deferral (WP-R2)                                               | Open               | Live `/version-matrix.html`: "Rejected post-cliff" (1), "suite v0.0.6 / v0.0.7" (2)                                          | The whole item                                                                                |
| P0.5 Stale metadata and the mcp stability section (WP-H1)                                       | Partial            | All six PyPI homepages and GitHub homepages now `https://camt053.com`                                                        | "19 tools" (code has 24); ROADMAP "written at v0.0.7"; no mcp stability section               |
| P0.6 This plan in the repository (WP-D1)                                                        | Partial            | `docs/IMPLEMENTATION-PLAN.md` on branch `docs/plan-standard` (this PR)                                                       | Merge; member READMEs link it                                                                 |
| P0.7 Required checks that can fail                                                              | Open               | F17: `ci.yml:292`, `:338` `continue-on-error: true` on two required checks                                                   | The whole item                                                                                |
| P1.1 Classify every bundled revision (WP-V1)                                                    | Open               | 17 of 42 bundled XSDs classify "unknown" (`schema_version.py:82-105`)                                                        | The whole item                                                                                |
| P1.2 Re-audit `main` weekly (WP-G1)                                                             | Partial            | `ci.yml:219-258` now audits every `requirements/*.txt`                                                                       | A schedule                                                                                    |
| P1.3 API-breakage check (WP-G2)                                                                 | Open               | No griffe or equivalent in `.github/`, `Makefile`, `pyproject.toml`                                                          | The whole item                                                                                |
| P1.4 Bundled XSDs proved to be the ISO publications (WP-C1)                                     | Open               | No manifest in `camt053/xsd/` (42 files, no other file)                                                                      | The whole item                                                                                |
| P1.5 Standard files, docs lint and Best Practices Silver (WP-H2)                                | Partial            | `LICENSES/` in mcp, mt940, mt942, writer-xlsx; `REUSE.toml` in mt940, mt942, writer-xlsx                                     | Core and lsp REUSE; `KEYS.asc`; `.editorconfig`; devcontainer; satellites' files; CII 5 and 2 |
| P2.1 Shared fixtures with bankstatementparser (WP-C2)                                           | Open               | No `tests/fixtures/shared/`                                                                                                  | The whole item                                                                                |
| P2.2 camt053.com current and machine-readable (WP-T1)                                           | Open               | `https://camt053.com/llms.txt` 404                                                                                           | The whole item                                                                                |
| P2.3 Generated CLI manpage and completions                                                      | Open               | No manpage or completion files                                                                                               | The whole item                                                                                |
| P2.4 camt.110 and camt.111 (ROADMAP v0.0.9)                                                     | Open, proposed Cut | D4 recommends pacs008 or camt-exceptions                                                                                     | D4                                                                                            |
| P2.5 Frozen classification and binding compatibility policy (ROADMAP v0.1.0)                    | Open               | ROADMAP v0.1.0, Q1 2027                                                                                                      | After P1.1 and P1.3                                                                           |
| P2.6 Streaming benchmarks on real MR2026 statements (ROADMAP v0.0.9)                            | Blocked            | No real T2 RTGS MR2026 statement under a licence that allows a committed fixture                                             | A statement source                                                                            |
| P2.7 Second maintainer (ROADMAP v0.0.8)                                                         | Blocked            | `MAINTAINERS.md` lists one person                                                                                            | A person                                                                                      |
| P2.8 ROADMAP v0.0.8 deliveries: MCP HTTP and SSE, NetSuite and SAP targets, 20 or more examples | Done               | `camt053-mcp` README "Transports"; `export_journal.py`; 28 files in `examples/`                                              | Nothing                                                                                       |
| P2.9 Cliff lessons-learned post (ROADMAP v0.0.9)                                                | Dropped            | Swift deferred the rule (Clearstream notice, updated 2026-09-22)                                                             | Nothing; P0.4 replaces it                                                                     |

**Next:** 0.0.27 across the family. First task: answer D6, then tag the core and
release in the family order (core, loaders and writer, lsp, mcp) so Suite
Consistency turns green.

### Earlier Status

- 2026-11-29 (plan 1, at `0d1cb83`, v0.0.26): 14 open Dependabot alerts (core 9,
  mcp 5), 28 open dependency PRs, 0 issues; the readiness check enforced the
  deferred November 2026 rule; average 6.0 over thirteen categories.
- 2026-06-22: v0.0.7 shipped "for the 14-16 November 2026 ISO 20022 cliff"
  (`docs/posts/2026-06-22-shipping-camt053-v006-for-the-november-2026-cliff.md`);
  the ROADMAP status block still dates from then.

## 2. Decisions

### Open

| ID  | Question                                                                                                                                                                                  | Options                                                                                                                                                  | Recommendation                                                                                                                                                                      | Blocks     |
| --- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- |
| D1  | Commercial stance for the camt053 family: does pain001's D10 (no hosted or paid work until a buyer and price are named) apply here? Pillars 4 and 5 stay undefined until this is answered | A: same as pain001 and pacs008 (free, adoption only); B: a paid route (support, private bank profiles); C: decide after a first design partner           | A: one maintainer, one trust story across the ISO 20022 families; revisit with pain001's D10                                                                                        | Section 4  |
| D2  | What does `check_cbpr_readiness` report for an unstructured-only address until Swift publishes a new date?                                                                                | A: warning with the rule ID and the deferral as source, error only under `strict=True`; B: keep the error (stricter than the network); C: drop the check | A, the same answer as pacs008's D2: an error the network would not raise is a false positive                                                                                        | P0.3       |
| D3  | Who owns camt.052, 053 and 054 reading in the portfolio? Raised as D3 in the bankstatementparser plan                                                                                     | A: bankstatementparser reads, camt053 keeps reversals; B: camt053 reads, bankstatementparser depends on it; C: keep both                                 | Decide once, in the bankstatementparser plan, after the shared-fixture comparison (P2.1); camt053 bundles all 42 XSDs and per-version profiles, which option A would have to absorb | P2.1       |
| D4  | Where do camt.110 and camt.111 (exceptions and investigations) live? The camt053 ROADMAP v0.0.9 lists them; pacs008's D3 recommends pacs008                                               | A: pacs008; B: camt-exceptions; C: camt053                                                                                                               | A or B, not camt053: these are FI-to-FI messages, outside the bank-to-customer scope the README draws                                                                               | P2.4, P0.4 |
| D5  | Which bundled revisions count as "current"? `.001.09` to `.001.12`, `camt.052.001.14` and `camt.054.001.14` ship XSDs but classify as "unknown"                                           | A: every bundled revision is current unless a cited source deprecates it; B: keep the curated set and stop claiming "every revision" in the README       | A: the parser and XSDs already support them; "unknown" for a bundled schema reads as a defect                                                                                       | P1.1       |
| D6  | Release 0.0.27 now, as a dependency and security release, or hold it for the readiness fix as plan 1's M1 bundled them?                                                                   | A: tag 0.0.27 now; readiness, docs and classification in 0.0.28; B: hold 0.0.27 until P0.3 and P0.4 land                                                 | A: 20 merged pull requests and the filelock floors are unreleased, Suite Consistency is red daily, and P0.3 waits on D2                                                             | P0.2       |

### Made

| ID        | Decision                                                                                                                                           | Date                                              | Effect on the Plan                                                                       |
| --------- | -------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| D7 (DM1)  | The six members release in lockstep at one version; `scripts/check_suite_consistency.py` checks PyPI daily                                         | In force by 2026-08-29                            | Every release in section 7 ships all six; P0.2 is one release across six repositories    |
| D8 (DM2)  | Ship the code under `Apache-2.0 OR MIT`                                                                                                            | 2026-08-23 (writer-xlsx #16)                      | Holds; REUSE metadata is the open part (P1.5)                                            |
| D9 (DM3)  | The MT940 loader rejects a `:25:` that identifies no account (breaking)                                                                            | 2026-08-28 (mt940 #18)                            | None                                                                                     |
| D10 (DM4) | Python 3.13 and 3.14 in the test matrix; 3.10 dropped in 0.0.24                                                                                    | 2026-08-29 (#19 in mt940, #93 in lsp); 2026-10-27 | None                                                                                     |
| D11 (DM5) | One stable required check per versioned matrix                                                                                                     | 2026-11-01 (#203 core, #149 mcp, #118 lsp)        | Gates in section 5 name those checks                                                     |
| D12 (DM6) | pain001 delegates camt parsing to `camt053 >=0.0.26` (pain001's D6)                                                                                | 2026-11-10                                        | A camt053 output change is breaking for pain001's `camt` extra too (P1.3)                |
| D13       | Advisory floors go in `pyproject.toml` and every `requirements/*.in` the package appears in, so no affected version resolves (AGENTS.md section 3) | 2026-12-06 (#223, mt942 #74)                      | P0.1 follows it; F20 is a ceiling that blocks a security update and gets the same review |

## 3. Snapshot

**What it does.** camt053 reads ISO 20022 camt.052, camt.053 and camt.054
statements in every revision from `.001.01` to `.001.14`, validates them against
42 bundled official XSDs (`camt053/xsd/`), applies per-version profiles
(`camt053/profiles/v02.py`, `v08.py`, `v13.py`, `v14.py`), finds entries by
return reason code (AC04 and the rest of `ExternalReturnReason1Code`) and
generates reversing entries as XSD-valid camt.053.001.14, never returning one
that does not validate (AGENTS.md section 1). Inbound XML goes through
`defusedxml`, or a hardened `lxml` parser on the optional fast path. It is
reached from Python (`camt053.services`), a Click CLI, a FastAPI REST API (the
`api` extra since 0.0.26), MCP (`camt053-mcp`, 24 tools) and LSP
(`camt053-lsp`), with MT940 and MT942 loaders and an Excel writer. Design
records are the design history file in `docs/dhf/` (eight documents); there is
no `docs/adr/`.

**Stack.** Python 3.11 minimum (CI on 3.11 to 3.14, Linux, macOS, Windows); 10
packages, 49 modules, 9,615 lines of non-test Python and 9,454 of tests (50 test
files, 628 test functions; `find` at `8f96129`); 9 required runtime dependencies
(click, colorama, defusedxml, jinja2, markupsafe, pygments, rich, xmlschema,
jsonschema) and 14 optional ones behind the `api`, `lxml` and `telemetry`
extras; 0 ADRs (8 DHF documents); 9 workflows; 12 required checks, signed
commits required, admins enforced, 0 required reviews; 19 entries in
`complexity-baseline.json`.

**Family.** camt053 (lead, v0.0.26), camt053-loader-mt940 (v0.0.26),
camt053-loader-mt942 (v0.0.26), camt053-lsp (v0.0.26), camt053-mcp (v0.0.26),
camt053-writer-xlsx (v0.0.26), all 2026-11-09. Full table in section 12.

**The plan.** This is plan 2. Plan 1 ("camt053 Implementation Plan", 2026-11-29,
at `0d1cb83`) set three milestones: M1 0.0.27 (WP-S1, WP-R1, WP-R2, WP-V1,
WP-H1), M2 0.0.28 (WP-G1, WP-G2, WP-C1, WP-H2, WP-D1) and M3 0.0.29 (WP-C2,
WP-T1). Of M1 only WP-S1's dependency half shipped (to `main`, unreleased);
WP-H1 is partial through homepages; WP-G1 is partial through wider audit
coverage; WP-H2 is partial through REUSE files in three satellites; WP-D1 is
this pull request. Every plan 1 work package keeps its WP ID in brackets on a P
item; DM1 to DM6 become D7 to D12.

### Drift Between the Plan and the Code

| Plan Says                                                                                      | Code or Repository Says                                                                                                                                                  | Action                                             |
| ---------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------- |
| Plan 1 F1: 14 alerts in core and mcp (soupsieve, opentelemetry-api)                            | Core and mcp 0 (#221, #223, #225; mcp #174); 30 filelock alerts in mt942 created 2026-12-06 although `requirements/audit.txt` pins 4.3.3 (#74)                           | Resolved for core and mcp; mt942 in P0.1 (F1, F18) |
| Plan 1 M1: 0.0.27 ships hygiene and the readiness fix together                                 | Hygiene merged, readiness not started; 0.0.27 dated 2026-12-06 in CHANGELOG, untagged                                                                                    | D6; P0.2 and P0.3 split across 0.0.27 and 0.0.28   |
| Plan 1 WP-R1: `profiles/v08.py:79` uses `ERROR` for the unstructured address                   | Wrong premise: line 79 is the parse failure; the v08 address finding is `WARNING` (`v08.py:90`). The `ERROR` is in `v13.py:103-104` (`CAMT.MR2026.UNSTRUCTURED_ADDRESS`) | Files line of P0.3 corrected                       |
| Plan 1 F6: satellite homepages point at GitHub                                                 | All six GitHub and PyPI homepages are `https://camt053.com` (with or without the slash)                                                                                  | Resolved                                           |
| Plan 1 F8: the audit covers only the runtime set                                               | `ci.yml:219-258` audits the Poetry environment and every `requirements/*.txt`                                                                                            | Resolved in part; the schedule is P1.2             |
| Plan 1 F12: Scorecard Vulnerabilities 7 on core; core 8.0                                      | Vulnerabilities 10; core 8.3 (2026-12-07)                                                                                                                                | Resolved                                           |
| Plan 1 Snapshot: 625 test functions in the core                                                | 628 test functions, 692 collected tests pass                                                                                                                             | Resolved                                           |
| Plan 1 F9: no REUSE metadata in core, mcp, lsp; mt940, mt942, writer-xlsx not named            | `LICENSES/` in mcp, mt940, mt942, writer-xlsx; `REUSE.toml` in mt940, mt942, writer-xlsx; core and lsp have neither                                                      | P1.5                                               |
| Plan 1 scored "C6 Quality gates 8" on "8 to 12 required checks"                                | Two of the core's 12 required checks (Performance Benchmarks, Mutation Testing) run with `continue-on-error: true`, so they report success whatever happens              | P0.7 (F17)                                         |
| ROADMAP v0.0.9 "streaming and back-pressure benchmarks against real T2 RTGS MR2026 statements" | Not carried by plan 1                                                                                                                                                    | Added as P2.6 (Blocked)                            |
| Not in plan 1                                                                                  | `cryptography = ">=50.0.0,<51.0.0"` (`pyproject.toml:73`) blocks Dependabot #228 (51.0.1)                                                                                | P0.1 (F20)                                         |

## 4. Commercial Lens

| Pillar              | Answer                                                                                                                                                                                                                                                                                                                                                                          |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| What                | Turn bank statements into typed data and drafted reversing entries, locally, with every output checked against the official XSD. The open core is the whole library; a paid tier could only begin at private bank profiles, ERP journal mappings beyond the shipped Xero, QuickBooks Online, NetSuite and SAP S/4HANA targets, or support. D1 has not decided any of them       |
| Why us              | One author maintains the outbound side (pain001, 11,581 downloads in the last month) and the inbound side (camt053, 5,302), so a payment can be followed from file to booking; 42 bundled XSDs and per-version profiles; a 100% line and branch coverage gate in every member                                                                                                   |
| Why now             | Swift postponed the CBPR+ removal of unstructured postal addresses from November 2026; Clearstream accepts them "until the revised industry implementation date is confirmed by Swift" (notice updated 2026-09-22, Read). A library that follows the dated rule, not a hard-coded date, is right on both sides of the change. pain001 0.0.85 made camt053 its camt reader (D12) |
| Why this investment | The readiness defect (F2, F3) undermines the one dated claim the suite leads with, and an unreleased hygiene branch (F7, F16) blocks every downstream install. Both come before new messages. Advise against camt.110 and camt.111 here (D4, P2.4) and against a hosted service                                                                                                 |
| Expected returns    | Undefined until D1. If A: adoption, measured by monthly downloads (core 5,302 on 2026-12-09, up from 3,707 on 2026-11-29) and by pain001 installs of the `camt` extra. If B: also enquiries for bank profiles                                                                                                                                                                   |

**Not in scope commercially:** a hosted statement-processing service (statements
carry account data; local-first is the trust story), telemetry by default (the
OpenTelemetry extra stays opt-in), and any lock-in to one ERP.

### The 2027 Horizon

- **Structured addresses, new date.** Swift postponed the CBPR+ change;
  Clearstream's notice (updated 2026-09-22) waits for Swift to confirm a revised
  date, and Société Générale's commentary expects the revised timeline by
  December 2026 (Claimed). No revised date was found on 2026-12-09 (Unverified).
  camt053 needs the date in data, not code (P0.3), before it is announced.
- **MT statements keep shrinking.** CBPR+ ended MT and ISO 20022 coexistence for
  payment instructions in November 2025 (Claimed, from plan 1's sources); MT940
  and MT942 statement traffic continues to move to camt.053 and camt.052, which
  the loaders bridge. The `mt-940` package still draws 743,401 downloads a month
  (pypistats, 2026-12-09), so the bridge has an audience.
- **AI assistants read statements.** The MCP server is the suite's
  fastest-moving surface (24 tools, HTTP, SSE and OAuth transports); its quality
  work sits in the ISO 20022 MCP Servers plan, not here.

### Competitors

Stars from the GitHub API and downloads from pypistats.org, both on 2026-12-09.
Vendor claims are their own.

| Tool                                      | Adoption                                                  | Best At                                                                    | Where camt053 Stands                                                                                            |
| ----------------------------------------- | --------------------------------------------------------- | -------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| bankstatementparser (same owner, v0.0.37) | 67 stars; 6,309 downloads a month                         | Many formats (CAMT, MT940, OFX, BAI2, CSV, PDF) into one transaction model | camt053 is camt-only but validates every revision against its XSD and generates reversals; D3 decides the split |
| Prowide ISO 20022 (Java)                  | 240 stars (`prowide/prowide-iso20022`), pushed 2026-11-27 | Every message and version; commercial validation add-ons                   | camt053 is Python, free and statement-focused; loses on breadth                                                 |
| mt940 (`WoLpH/mt940`, PyPI `mt-940`)      | 106 stars; 743,401 downloads a month                      | Parsing MT940 into Python objects                                          | The mt940 loader targets camt.053 output, not a parsed MT940 model; far smaller adoption                        |
| ERP and TMS built-in importers            | Not measured                                              | Statement import inside the ledger                                         | camt053 is a library and CLI with no UI (README "When not to use camt053")                                      |
| pain001 `camt` extra                      | Delegates to camt053 since 0.0.85 (D12)                   | Payment-side reconciliation                                                | Not a competitor: a consumer                                                                                    |

#### Table Stakes camt053 Lacks

- A published conformance fixture set from usage guidelines (CBPR+, SEPA, one
  domestic market) that parses in every revision (P2.1).
- Proof that the bundled XSDs are the ISO publications (P1.4).
- An API-breakage check, given that pain001 depends on the output (P1.3).

#### Advantages camt053 Can Own

- **Free, local, XSD-checked reading of every camt.05x revision.** 42 schemas
  bundled; no other Python package found bundles them.
- **Readiness findings that cite the rule and its date, and stay right when the
  date moves.** Only once P0.3 ships; today it is the weakest claim.
- **One reader behind five surfaces.** Library, CLI, REST, MCP and LSP all call
  `camt053.services`.

### Research Baseline

camt053 implements published standards; no research paper underpins it. The
baseline is the standards themselves.

| Work                                                                     | Idea                                                          | Use in camt053                                       | Mark           |
| ------------------------------------------------------------------------ | ------------------------------------------------------------- | ---------------------------------------------------- | -------------- |
| ISO 20022 message definitions, camt.052, 053, 054 `.001.01` to `.001.14` | The authoritative XSDs                                        | Bundled in `camt053/xsd/`; provenance unproved (F11) | Kept, P1.4     |
| Swift CBPR+ usage guidelines and the structured-address change           | Which revision and address form the network accepts, and when | `check_cbpr_readiness`, profiles                     | Modified, P0.3 |

## 5. Scored Audit

Scores describe the lead repository; where a member is weaker in a category, the
weakest member sets the score and the evidence says so.

### Engineering Scorecard

| Category                      | Score | Primary Bottleneck                                                                                                                                         | Key Unlock to 10                                                                                 |
| ----------------------------- | ----- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| Architecture and Features     | 6/10  | The readiness check enforces a deferred rule from a hard-coded date (F2); 17 of 42 bundled revisions classify "unknown" (F4)                               | A dated-rule registry behind readiness, profiles and MCP (P0.3); one classification table (P1.1) |
| Performance and Resources     | 6/10  | Benchmarks and a stress suite exist, but the required Performance Benchmarks check runs with `continue-on-error: true` and tolerates a 200% slowdown (F17) | A gate that can fail at a defended threshold (P0.7)                                              |
| Security and Supply Chain     | 7/10  | 30 open alerts in mt942 (F1, F18); CII 5 on core and 2 on loaders and writer; no `KEYS.asc`, no REUSE in core (F9, F12)                                    | Zero alerts in all six (P0.1), weekly audit (P1.2), REUSE and Silver (P1.5)                      |
| Verification and Reliability  | 7/10  | Tests pin the deferred rule as correct; no API-breakage check (F10); XSD provenance unchecked (F11); mutation required but cannot fail (F17)               | P0.3's failing test first, P1.3, P1.4, P0.7                                                      |
| Product, DX and Observability | 6/10  | Nothing merged since 2026-11-09 is released (F7, F16); the site and ROADMAP describe the cliff as in force (F3); "19 tools" against 24 (F6)                | Release 0.0.27 (P0.2), docs on the deferral (P0.4), metadata held by a check (P0.5)              |

#### Architecture and Features: 6 to 10

**Strong.** One facade, `camt053.services`, behind five surfaces (library, CLI,
REST, MCP, LSP), so a fix reaches every member (AGENTS.md "What this repository
is"). 42 official XSDs for camt.052, 053 and 054 `.001.01` to `.001.14`;
per-version profiles dispatched by namespace (`camt053/profiles/registry.py`); a
lenient batch mode that reports corrupt entries in a `ParseReport` instead of
dropping them; deterministic reversal IDs; an HMAC hash-chain audit log
(`camt053.audit`); idempotency keys on `(MsgId, StmtId, ElctrncSeqNb)`. The REST
stack moved behind the `api` extra in 0.0.26, so parsing pulls no web
dependency. MT940 and MT942 loaders and an Excel writer extend it without
touching the core.

**Blockers.**

- `check_cbpr_readiness` returns `cbpr_ready: False` and an `error` for every
  unstructured-only address against `CBPR_CUTOVER_DATE = "2026-11-16"`
  (`cbpr_readiness.py:55`, `:259-265`), a rule Swift postponed (F2).
  `profiles/v13.py:103-104` raises the same as an `ERROR`; `camt053-mcp`
  `server.py:602`, `:625` repeat the date.
- 17 bundled revisions (`.001.01`, `.001.09` to `.001.12`, `camt.052.001.14`,
  `camt.054.001.14`) classify "unknown" (`schema_version.py:82-105`, F4); the
  deprecation of `.001.02` to `.001.07` cites no source (F5).
- camt.110 and camt.111 sit on the ROADMAP without an owner (D4, P2.4).

**Plan blind spots.** Plan 1 placed the `ERROR` in `v08.py:79`, which is the
parse failure; the v08 address finding is already a `WARNING` and the strict one
is MR2026's in `v13.py`.

**The 10/10 bar.** (1) Every dated rule lives in one registry with a source URL,
retrieval date and `review_by`; readiness, profiles, MCP and LSP read it; no
date literal outside it (P0.3). (2) Every bundled revision has a classification
with a cited source, and the README table is generated from it (P1.1). (3) The
bundled XSDs match recorded hashes of the ISO downloads (P1.4). (4) A shared
fixture set parses in every revision (P2.1). **Gate:** `Test (all)` (required)
plus a `schemas-provenance` job (to be required).

#### Performance and Resources: 6 to 10

**Strong.** `tests/test_benchmarks.py` (perf marker) compares against
`.benchmarks/baseline/0001_baseline.json`; `tests/test_stress.py` covers load,
large documents and soak; `docs/BENCHMARKS.md` publishes numbers; the optional
`lxml` path validates "about 31 times faster" than pure Python (`pyproject.toml`
comment) and can never turn a rejected document into an accepted one. Streaming
parsing exists for large statements.

**Blockers.**

- The required `Performance Benchmarks` check runs with `continue-on-error:
  true` (`ci.yml:292`), so a regression never turns it red, and its threshold is
  `--benchmark-compare-fail=mean:200%` (F17).
- The baseline is one file from an early release; nothing re-baselines it per
  release or records the runner.
- No benchmark on real MR2026 statements (P2.6, blocked on a source).

**Plan blind spots.** Plan 1 excluded performance from the scorecard; the job it
would have relied on cannot fail.

**The 10/10 bar.** (1) `Performance Benchmarks` without `continue-on-error`, at
a threshold defended in `docs/BENCHMARKS.md` (for example 25% on the mean),
shown to block a reintroduced slowdown (P0.7). (2) The baseline re-recorded at
each release with the runner type. (3) The README benchmark table generated from
the baseline file. **Gate:** `Performance Benchmarks` (required, and able to
fail).

#### Security and Supply Chain: 7 to 10

**Strong.** Untrusted XML through `defusedxml` or `_hardened_lxml_parser()` (no
entities, no DTD, no network; AGENTS.md invariant 5). Every advisory floored in
`pyproject.toml` with its GHSA in a comment (anyio, cryptography, h11, idna,
python-dotenv, pyyaml, certifi, lxml, starlette, pydantic, fastapi). Hash-pinned
`requirements/*.txt`; actions pinned by SHA; signed commits required on `main`;
sigstore signatures, PEP 740 attestations, SLSA build provenance, CycloneDX and
SPDX SBOMs per release; CodeQL, bandit (no issues), ClusterFuzzLite on pull
requests and on a schedule. On 2026-12-09 the core had 0 alerts of each kind and
`pip-audit` found nothing in four requirement sets; Scorecard 8.3.

**Blockers.**

- `camt053-loader-mt942` has 30 open filelock alerts on `requirements/audit.txt`
  (5 medium, 25 low, created 2026-12-06) although the file on `main` pins 4.3.3
  (#74); the dependency-graph SBOM lists both 4.2.9 and 4.3.3 (F1, F18).
- `cryptography = ">=50.0.0,<51.0.0"` (`pyproject.toml:73`) blocks
  Dependabot #228 to 51.0.1; an upper bound on a security-critical package
  delays the next fix (F20).
- The audit runs on push and pull request only, so an advisory published between
  merges waits for Dependabot (F8).
- CII Best Practices 5 on core and mcp, 2 on the loaders and writer (F12); no
  `KEYS.asc`; no `REUSE.toml` or `LICENSES/` in core and lsp (F9).

**Plan blind spots.** Plan 1 did not record that a floor's companion ceiling
(`<51.0.0`) also needs review when an advisory lands.

**The 10/10 bar.** (1) Zero open alerts of each kind in all six members on two
consecutive weekly checks (P0.1). (2) A scheduled audit of every requirement set
that opens an issue when red (P1.2). (3) REUSE lint clean and `KEYS.asc`
published in every member (P1.5). (4) CII Silver on every member and Scorecard
at least 9 where the ceilings allow (P1.5). **Gate:** `Dependency Audit`
(required) and its schedule (to be added).

#### Verification and Reliability: 7 to 10

**Strong.** 100% line and branch coverage enforced (2,144 statements, 478
branches, 0 missed on 2026-12-09); 692 tests pass locally in 41 s; tests on
Python 3.11 to 3.14 across Linux, macOS and Windows; mypy `--strict`; complexity
ceilings with a 19-entry baseline that only shrinks
(`scripts/check_complexity.py`); ClusterFuzzLite fuzzing; every example in
`examples/` executed by `make check`; a checksummed suite conformance test
shared by all six members.

**Blockers.**

- The suite pins the deferred rule as correct:
  `test_unstructured_only_address_is_an_error`
  (`tests/test_cbpr_readiness.py:143`) and six assertions on `"2026-11-16"`
  (`test_cbpr_readiness.py:49`, `:57`, `:160`; `test_api.py:168`;
  `test_cli.py:445`, `:469`) (F2).
- No API-breakage check against the last release, although the README "Stability
  guarantees" makes output the breaking axis and pain001 depends on it (F10).
- Nothing checks that the 42 XSDs are the ISO publications (F11).
- `Mutation Testing (advisory)` is a required check that cannot fail
  (`ci.yml:338`, F17).

**Plan blind spots.** Plan 1 counted mutation testing as a gate.

**The 10/10 bar.** (1) The readiness tests assert the registry's behaviour,
written first and seen to fail (P0.3). (2) An API and output compatibility job
against the last tag is required (P1.3). (3) XSD hashes verified in CI (P1.4).
(4) Mutation testing either gates changed modules at a stated score or leaves
the required list (P0.7). **Gate:** `Test (all)` (required); `API compatibility`
and `schemas-provenance` (to be required).

#### Product, DX and Observability: 6 to 10

**Strong.** A README in the family shape (Install, Requirements, Quick Start,
When not to use, Security, Documentation, Stability guarantees, License); a
Sphinx site at camt053.com built with `-W` and deployed from `docs.yml`; 28
runnable examples; a Docker image; OpenTelemetry tracing and RED metrics behind
an opt-in extra that degrades to a no-op; stable error codes tested by
`test_known_error_codes_are_stable`; the MCP server with stdio, streamable HTTP,
SSE and OAuth transports.

**Blockers.**

- Nothing merged since 2026-11-09 reached users: 14 to 21 commits per member,
  CHANGELOG `[0.0.27] - 2026-12-06` without a tag; Suite Consistency red since
  2026-12-07 (F7, F16).
- `docs/version-matrix.md:23` "Rejected post-cliff", `:56` "The 14-16 November
  2026 cliff"; `ROADMAP.md:11`; README Capabilities row "CBPR+ November 2026
  pre-flight" (`README.md:196`); `api/app.py:205`; the live site matches (F3).
- `camt053-mcp`'s GitHub description says "19 tools" (24 in `server.py`); the
  ROADMAP status was "written at v0.0.7"; the mcp README has no "Stability
  guarantees" section (F6, F15).
- No `llms.txt` (404) and the June cliff post still featured (F13); no CLI
  manpage or completions (F23).
- Adoption: 3 stars, 5,302 downloads a month, no named production user.

**Plan blind spots.** Plan 1 did not foresee that the 0.0.27 branch would merge
and then sit untagged, which turned the suite's own consistency check red.

**The 10/10 bar.** (1) Each merged change is released within one release cycle
and Suite Consistency stays green (P0.2). (2) No page states a date the rule
registry does not hold, checked by a docs test (P0.4). (3) Repository
descriptions and tool counts generated or checked by
`check_suite_consistency.py` (P0.5). (4) `llms.txt` served and the front page
features current pages (P2.2). (5) Generated manpage and completions (P2.3).
Adoption is a ceiling. **Gate:** `Build docs` (required), `Suite Consistency`
(daily).

### Repository Standard

| #   | Category                        | Score   | Evidence                                                                                                                                                                                                                                                                                                                                               | Gate That Holds It                                        |
| --- | ------------------------------- | ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------- |
| C1  | Identity and README             | 7       | Every section of the family README shape in the core, badges, a "When not to use" section, Stability guarantees; `scripts/verify_versions.py` holds the latest-release line. Costs: cliff claims in the README and ROADMAP (F3); mcp lacks a stability section and its description says 19 tools (F6, F15)                                             | `verify_versions.py` in `make check`; `Lint & Type Check` |
| C2  | Documentation                   | 6       | `docs/` root, Sphinx manual on camt053.com with `-W`, `DEVELOPMENT.md`, `docs/ARCHITECTURE.md`, `docs/COMPARISON.md`, `docs/POLICIES.md`, an eight-document DHF. Costs: no ADRs, no migration guides, no link check (F21); stale version matrix (F3); `DEVELOPMENT.md` missing in mcp, lsp, mt942 (F9)                                                 | `Build docs` (required)                                   |
| C3  | Build and Install UX            | 6       | `Makefile` (`check`, `test`, `lint`, `pip-compile`) in all six, Dockerfile, hash-pinned requirement sets, `Smoke Test` required. Costs: no generated manpage or completions for the `camt053` CLI (F23)                                                                                                                                                | `Smoke Test` (required)                                   |
| C4  | Releases and Pre-built Binaries | 7       | Tag-triggered `release.yml` with a `workflow_dispatch` path, titles `camt053 0.0.26`, notes with Highlights, What's Changed and Checksums, sigstore, PEP 740, SLSA provenance, CycloneDX and SPDX SBOMs, Keep a Changelog. Costs: 0.0.27 dated, merged and untagged (F7, F16); Signed-Releases 8. Pre-built binaries do not apply (pure-Python wheels) | `release.yml` (not a status check)                        |
| C5  | Packaging and Distribution      | 6       | PyPI for all six through trusted publishing, a Docker image (`docker.yml`), an MCP registry entry. Costs: no `docs/packaging.md`, no conda-forge or distro package, no Repology                                                                                                                                                                        | `release.yml`, `Docker Build (validation)` (required)     |
| C6  | Quality Gates in CI             | 7       | 12 required checks: tests on 3.11 to 3.14 across three operating systems, 100% coverage, mypy strict, complexity ceilings, bandit, CodeQL, lockfile match, smoke, docs. Costs: two required checks cannot fail (F17); no API-breakage check (F10); no docs lint                                                                                        | Branch protection on `main`                               |
| C7  | Supply Chain and Security       | 6       | `SECURITY.md` with SSDF mapping; `pip-audit` over every requirement set; actions pinned by SHA; Scorecard 8.3; advisory floors documented. Costs: 30 alerts in mt942 (F1); no `KEYS.asc`; no REUSE in core and lsp; CII 5 (F9, F12); not scheduled (F8)                                                                                                | `Dependency Audit` (required)                             |
| C8  | Community and Governance        | 7       | Core has CODE_OF_CONDUCT, CONTRIBUTING, GOVERNANCE, SUPPORT, AGENTS, CITATION.cff, MAINTAINERS, CODEOWNERS, issue and PR templates, pre-commit. Costs: no `.editorconfig`, no devcontainer, no markdownlint or codespell job; satellites miss AGENTS, GOVERNANCE, DEVELOPMENT or pre-commit (F9)                                                       | `Suite Consistency` (daily; red, F16)                     |
|     | **Average**                     | **6.5** |                                                                                                                                                                                                                                                                                                                                                        |                                                           |

### Score History

| Date       | Engineering | Repository | Change and Reason                                                                                                                                                                                                                                                                                                                              |
| ---------- | ----------- | ---------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 2026-12-09 | 6.4         | 6.5        | Plan 2 at `8f96129`: first score on the five engineering categories (6, 6, 7, 7, 6). Repository standard re-scored: C2 7 to 6 (no link check, no ADRs), C3 7 to 6 (no manpage), C6 8 to 7 (F17), C7 5 to 6 (core alerts closed, mt942 opened)                                                                                                  |
| 2026-11-29 | 6.0         | 6.8        | Plan 1: thirteen categories averaging 6.0 (C1 to C8: 7, 7, 7, 7, 6, 8, 5, 7; P1 Correctness 7, P2 Standards conformance 5, P3 Regulatory currency 3, P4 Docs site 6, P5 Adoption 3). Mapped onto the five: Architecture (P1, P2, P3) 5.0; Performance not scored; Security (C7) 5; Verification (C6) 8; Product (C1, C2, P4, P5) 5.8; mean 6.0 |

### Ceilings Code Cannot Lift

| Item                          | Today                                                          | Ceiling Now                | What Lifts It                                                                                         |
| ----------------------------- | -------------------------------------------------------------- | -------------------------- | ----------------------------------------------------------------------------------------------------- |
| Scorecard Code-Review         | 0 on all six (2026-12-07)                                      | 0 with one maintainer      | A second reviewer (P2.7, Blocked)                                                                     |
| Scorecard Contributors        | 0 on all six                                                   | 0                          | Contributors from other organisations                                                                 |
| Scorecard Branch-Protection   | Core, mcp, lsp 3; mt940, mt942, writer-xlsx -1 (token-limited) | 3 with no required reviews | A second maintainer for reviews; a fine-grained token for the Scorecard action on the -1 repositories |
| OpenSSF Best Practices Gold   | Not applied                                                    | Needs two maintainers      | A second maintainer                                                                                   |
| Swift and ISO 20022 authority | Not ours                                                       | Permanent                  | None: camt053 cites sources, it is not one                                                            |
| Adoption                      | 3 stars, 5,302 downloads a month (2026-12-09)                  | Set by the market          | Users; P0.4 and P2.2 make the claims right, nothing makes camt053 adopted                             |

## 6. Findings

Line numbers are at `8f96129` (core) unless marked. F1 to F15 come from plan 1
(2026-11-29, at `0d1cb83`) with their evidence refreshed; F16 to F23 are new in
this version.

| ID  | Severity | Category                        | Finding                                                                                                                                                                                                                                                                                                                                                                | Evidence                                                                                                                                                     | Provenance | Fixed By                  |
| --- | -------- | ------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------- | ------------------------- |
| F1  | High     | Security and Supply Chain       | Open Dependabot alerts in the family. Plan 1: 14 in core and mcp (soupsieve, opentelemetry-api), now 0 there. Today: 30 filelock alerts in mt942 and 20 open dependency PRs across the family                                                                                                                                                                          | `gh api .../dependabot/alerts?state=open --jq length` per member; `gh pr list`, 2026-12-09                                                                   | Verified   | P0.1 (Partial)            |
| F2  | High     | Architecture and Features       | `check_cbpr_readiness` reports every unstructured-only postal address as an `error` and returns `cbpr_ready: False` against a hard-coded 2026-11-16, a rule Swift postponed; the tests pin it                                                                                                                                                                          | `cbpr_readiness.py:19`, `:55`, `:259-265`; `profiles/v13.py:103-104`; mcp `server.py:602`, `:625`; `tests/test_cbpr_readiness.py:143` passes in `make check` | Verified   | P0.3                      |
| F3  | High     | Product, DX and Observability   | camt053.com, the ROADMAP, the README and the API docstring describe the November 2026 cliff as in force; no page mentions the postponement                                                                                                                                                                                                                             | `docs/version-matrix.md:23`, `:56`; `ROADMAP.md:11`; `README.md:196`; `api/app.py:205`; live `/version-matrix.html` "Rejected post-cliff", 2026-12-09        | Verified   | P0.4                      |
| F4  | Medium   | Architecture and Features       | 17 bundled revisions classify "unknown" while the README says every revision `.001.01` to `.001.14` is read                                                                                                                                                                                                                                                            | `schema_version.py:82-105` (7 current, 18 deprecated, 42 XSDs)                                                                                               | Verified   | P1.1                      |
| F5  | Medium   | Architecture and Features       | The version matrix calls `.001.02` to `.001.07` "Rejected post-cliff" without a source; CBPR+ never accepted them and `.001.02` remains in domestic and SEPA use                                                                                                                                                                                                       | `docs/version-matrix.md:23`                                                                                                                                  | Inferred   | P1.1                      |
| F6  | Medium   | Product, DX and Observability   | Stale metadata: mcp description "19 tools" (24 `@server.tool` in `server.py`); ROADMAP status "written at v0.0.7"; version matrix headed "suite v0.0.6 / v0.0.7". Homepages, plan 1's fourth point, are fixed                                                                                                                                                          | `gh repo view sebastienrousseau/camt053-mcp`; `grep -c '@server.tool'` = 24; `ROADMAP.md:15`                                                                 | Verified   | P0.5 (Partial)            |
| F7  | Medium   | Releases and Pre-built Binaries | Every member is 14 to 21 commits ahead of v0.0.26; the core's CHANGELOG dates 0.0.27 2026-12-06 with no tag                                                                                                                                                                                                                                                            | `gh api .../compare/v0.0.26...main`; `CHANGELOG.md:8`                                                                                                        | Verified   | P0.2                      |
| F8  | Medium   | Quality Gates in CI             | The audit runs on push and pull request only; it now covers every requirement set, but nothing re-audits `main` on a schedule                                                                                                                                                                                                                                          | `ci.yml:3-6` triggers; `ci.yml:219-258`                                                                                                                      | Read       | P1.2 (Partial)            |
| F9  | Medium   | Community and Governance        | Standard files missing: core lacks `.editorconfig`, `.devcontainer/`, `KEYS.asc`, `REUSE.toml`, `LICENSES/`; lsp lacks `DEVELOPMENT.md` and REUSE; mcp lacks `DEVELOPMENT.md` and `REUSE.toml`; mt940 lacks AGENTS, GOVERNANCE, pre-commit; mt942 lacks AGENTS, DEVELOPMENT, GOVERNANCE, MAINTAINERS, SUPPORT, pre-commit; writer-xlsx lacks GOVERNANCE and pre-commit | `gh api repos/sebastienrousseau/<repo>/contents` per member, 2026-12-09                                                                                      | Verified   | P1.5                      |
| F10 | Medium   | Verification and Reliability    | No API or output breakage check against the last release in any member                                                                                                                                                                                                                                                                                                 | No griffe or equivalent in `.github/`, `Makefile`, `pyproject.toml`                                                                                          | Read       | P1.3                      |
| F11 | Medium   | Verification and Reliability    | Nothing checks that the 42 bundled XSDs are the unmodified ISO 20022 publications; AGENTS.md section 4 says they are verbatim                                                                                                                                                                                                                                          | `ls camt053/xsd` (42 `.xsd`, no manifest)                                                                                                                    | Read       | P1.4                      |
| F12 | Low      | Security and Supply Chain       | Scorecard CII-Best-Practices 5 on core and mcp, 2 on mt940, mt942 and writer-xlsx (lsp 10)                                                                                                                                                                                                                                                                             | Scorecard API, runs of 2026-12-07                                                                                                                            | Verified   | P1.5                      |
| F13 | Low      | Product, DX and Observability   | camt053.com has no `llms.txt` and still features the June cliff post                                                                                                                                                                                                                                                                                                   | `curl -o /dev/null -w '%{http_code}' https://camt053.com/llms.txt` = 404; last-modified 2026-12-06                                                           | Verified   | P2.2                      |
| F14 | Low      | Architecture and Features       | Two CAMT readers in the portfolio (camt053, bankstatementparser) with no shared fixtures to show where they disagree                                                                                                                                                                                                                                                   | bankstatementparser plan D3 and WP-M5                                                                                                                        | Read       | P2.1                      |
| F15 | Low      | Product, DX and Observability   | The `camt053-mcp` README has no "Stability guarantees" section; the other five do                                                                                                                                                                                                                                                                                      | mcp `README.md` headings, 2026-12-09                                                                                                                         | Verified   | P0.5                      |
| F16 | Medium   | Quality Gates in CI             | The core's scheduled Suite Consistency job has failed every day since 2026-12-07 ("camt053: tree is 0.0.27 but PyPI has 0.0.26") and nobody acted; a red default branch                                                                                                                                                                                                | `gh run view 48245939642 --log-failed`; runs of 2026-12-07, 08, 09                                                                                           | Verified   | P0.2                      |
| F17 | Medium   | Quality Gates in CI             | Two required checks, `Performance Benchmarks` and `Mutation Testing (advisory)`, run with `continue-on-error: true`, so they report success whatever the result; the benchmark tolerates a 200% mean slowdown                                                                                                                                                          | `ci.yml:292`, `:313`, `:338`; required contexts from branch protection                                                                                       | Verified   | P0.7                      |
| F18 | Low      | Security and Supply Chain       | mt942's 30 filelock alerts stay open although `requirements/audit.txt` on `main` pins `filelock==4.3.3` and `audit.in` floors 4.3.0 (#74); the dependency-graph SBOM still lists 4.2.9 beside 4.3.3                                                                                                                                                                    | `gh api repos/.../camt053-loader-mt942/dependency-graph/sbom`; contents API, 2026-12-09                                                                      | Verified   | P0.1                      |
| F19 | Low      | Product, DX and Observability   | Wrong premise in plan 1: the unstructured-address `ERROR` it placed at `profiles/v08.py:79` is the parse-failure finding; v08's address finding is a `WARNING` (`v08.py:90`); the `ERROR` is MR2026's in `v13.py:103-104`                                                                                                                                              | Source at `8f96129`                                                                                                                                          | Read       | P0.3                      |
| F20 | Low      | Security and Supply Chain       | `cryptography = ">=50.0.0,<51.0.0"` in the `api` extra blocks Dependabot #228 (51.0.1)                                                                                                                                                                                                                                                                                 | `pyproject.toml:73`; PR #228 open since 2026-12-07                                                                                                           | Verified   | P0.1                      |
| F21 | Low      | Documentation                   | No link check or Markdown lint in CI; Sphinx `-W` catches build warnings only                                                                                                                                                                                                                                                                                          | `docs.yml:61-62`; no markdownlint or codespell in `.pre-commit-config.yaml` or workflows                                                                     | Read       | P1.5                      |
| F22 | Low      | Security and Supply Chain       | Observation for the ISO 20022 MCP Servers plan: `camt-exceptions.com`, camt-exceptions' PyPI homepage, is still unregistered (RDAP 404, no DNS), so anyone can register it                                                                                                                                                                                             | `curl https://rdap.verisign.com/com/v1/domain/camt-exceptions.com` = 404; `dig` empty, 2026-12-09                                                            | Verified   | Not this plan (section 9) |
| F23 | Low      | Build and Install UX            | The `camt053` CLI has no generated manpage or shell completions                                                                                                                                                                                                                                                                                                        | No `man/` or completion output in the build, `Makefile` or `release.yml`                                                                                     | Read       | P2.3                      |

## 7. The Plan

Every item is marked Kept, Modified, Added or Cut against plan 1, which this
version replaces. Plan 1's work packages keep their WP IDs in brackets; ROADMAP
items plan 1 tracked in its status table are P2.4 to P2.9. Each phase is
shippable on its own. Work lands on one `feat/v<next>` branch per release (patch
bump +0.0.1, AGENTS.md invariant 1) through one pull request per member, core
first; commits are conventional, signed off and carry an `Assisted-by:` trailer;
a bug fix starts with a test seen to fail. Effort: S up to 3 days, M 1 to 2
weeks, L 3 to 4 weeks (Inferred). Owner: Sebastien Rousseau for every item.

Every item keeps the core's invariants: output is the contract (a change to
reversal XML, JSON, CSV or an error code is breaking, AGENTS.md invariant 4);
untrusted XML never reaches a parser that resolves DTDs or entities (invariant
5); 100% line and branch coverage, cyclomatic at most 10, cognitive at most 15,
Halstead at most 30, 60 lines per function and 500 per file, with a baseline
that only shrinks; `make check` green before a pull request; the six members
release in lockstep (D7).

### P0: Critical Fixes and Live Obligations (0.0.27 and 0.0.28)

| Item                                                      | Mark                                                                          | State   | Change                                                                                                                                                                                                                             | Done When                                                                                                                                                                                                                                           |
| --------------------------------------------------------- | ----------------------------------------------------------------------------- | ------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| P0.1 Close the alerts and dependency PRs (WP-S1)          | Modified: mt942 and the cryptography ceiling added; release split out to P0.2 | Partial | Fold each member's open Dependabot PRs; resolve mt942's filelock alerts (re-run the dependency graph or dismiss as fixed with the #74 evidence); review the `cryptography <51` ceiling and take 51.0.1 if the `api` tests pass     | `gh api "repos/sebastienrousseau/<repo>/dependabot/alerts?state=open" --jq length` is 0 for all six and `gh pr list` shows no Dependabot PR older than 7 days. **Partial 2026-12-06:** core #221, #223, #225 and mcp #174 closed plan 1's 14 alerts |
| P0.2 Release 0.0.27 across the family (WP-S1, part)       | Modified: split from WP-S1 by D6                                              | Next    | Tag `v0.0.27` in the core, then loaders and writer, lsp, mcp; notes in the house format; re-date `[0.0.27]` to the tag day                                                                                                         | `gh release view v0.0.27` shows `camt053 0.0.27` in all six and the next Suite Consistency run is green                                                                                                                                             |
| P0.3 Readiness check follows the deferral (WP-R1)         | Modified: Files corrected (F19); tests named                                  | Open    | Move dated rules into `camt053/compliance/rules.toml`; with no published date the unstructured-address finding is a `warning` with the rule ID and source; `strict=True` restores `error`; profiles, MCP and LSP read the registry | `test_unstructured_address_is_warning_after_deferral` passes and `grep -rn '2026-11-16' camt053` matches only `rules.toml`                                                                                                                          |
| P0.4 Docs and camt053.com on the deferral (WP-R2)         | Kept                                                                          | Open    | Rewrite the version matrix from the registry with the postponement and its source; banner on the June post; ROADMAP status rewritten at 0.0.28; capability renamed "CBPR+ structured-address readiness"                            | `curl -s https://camt053.com/version-matrix.html \| grep -c 'Rejected post-cliff'` returns 0                                                                                                                                                        |
| P0.5 Stale metadata and the mcp stability section (WP-H1) | Modified: homepages done                                                      | Partial | `gh repo edit` mcp description from the generated tool count; mcp README "Stability guarantees"; tool count and description checked by `check_suite_consistency.py`                                                                | The consistency script passes in all six with the new checks. **Partial by 2026-12-09:** all six homepages are `https://camt053.com`                                                                                                                |
| P0.6 This plan in the repository (WP-D1)                  | Kept                                                                          | Partial | Commit `docs/IMPLEMENTATION-PLAN.md`; update it and the artifact in the same session from now on                                                                                                                                   | The file is on `main`. **Partial 2026-12-09:** branch `docs/plan-standard`, pull request open                                                                                                                                                       |
| P0.7 Required checks that can fail                        | Added                                                                         | Open    | Remove `continue-on-error` from `Performance Benchmarks` with a defended threshold; make mutation a gate on changed modules or drop it from the required list                                                                      | A pull request with a deliberate 2x slowdown turns `Performance Benchmarks` red                                                                                                                                                                     |

### P1: Core Architecture and Performance (0.0.28 and 0.0.29)

| Item                                                             | Mark                                           | State   | Change                                                                                                                                                                                                                                  | Done When                                                                                                                                                                                                 |
| ---------------------------------------------------------------- | ---------------------------------------------- | ------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| P1.1 Classify every bundled revision from one table (WP-V1)      | Kept                                           | Open    | `camt053/schema_versions.toml` (revision, status, source, note) drives `CURRENT_SCHEMA_VERSIONS`, `DEPRECATED_SCHEMA_VERSIONS`, the README table and the version matrix                                                                 | A parametrised test over every file in `camt053/xsd/` finds no "unknown"; fails today for 17                                                                                                              |
| P1.2 Re-audit `main` weekly (WP-G1)                              | Modified: requirement-set coverage done        | Partial | Add `schedule` to the audit job in all six; a red scheduled run opens an issue                                                                                                                                                          | `gh run list -e schedule --workflow CI` shows a weekly audit in all six. **Partial 2026-12-09:** `ci.yml:219-258` audits every `requirements/*.txt`                                                       |
| P1.3 API and output breakage check (WP-G2)                       | Kept                                           | Open    | `griffe check camt053 --against v<last>` plus a golden-output diff of `parse`, `entries --format json` and a reversal; required in all six                                                                                              | A branch that renames a public function in `camt053.services` fails the job                                                                                                                               |
| P1.4 Prove the bundled XSDs are the ISO publications (WP-C1)     | Kept                                           | Open    | `camt053/xsd/SHA256SUMS` with source URL and retrieval date; CI verifies; a scheduled job re-downloads and diffs                                                                                                                        | `scripts/verify_xsd_provenance.py` passes and `schemas-provenance` is required                                                                                                                            |
| P1.5 Standard files, docs lint and Best Practices Silver (WP-H2) | Modified: link check and docs lint added (F21) | Partial | Fill the files F9 lists; `REUSE.toml` and `LICENSES/` in core and lsp; publish `KEYS.asc`; `.editorconfig` and a devcontainer; markdownlint, codespell and Sphinx `linkcheck` in a docs-lint job; Silver questionnaire for core and mcp | `reuse lint` passes in all six; the consistency check lists no missing file; Scorecard CII at least 7 in all six. **Partial by 2026-12-09:** REUSE files in mt940, mt942, writer-xlsx; `LICENSES/` in mcp |

### P2: Differentiators Backed by Research (0.0.30 and later)

| Item                                                                                                     | Mark                                          | State   | Change                                                                                                                                                          | Done When                                                                                         |
| -------------------------------------------------------------------------------------------------------- | --------------------------------------------- | ------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| P2.1 Shared fixtures with bankstatementparser (WP-C2)                                                    | Kept                                          | Open    | A fixture set (usage-guideline samples where licences allow, synthetic files per revision) run through both readers; a field-level difference report decides D3 | A dated comparison report is committed and D3 is answered                                         |
| P2.2 camt053.com current and machine-readable (WP-T1)                                                    | Kept                                          | Open    | Generate `llms.txt` from the toctree; feature the version matrix and readiness page instead of the June post                                                    | `curl -o /dev/null -w '%{http_code}' https://camt053.com/llms.txt` returns 200                    |
| P2.3 Generated CLI manpage and completions                                                               | Added                                         | Open    | Generate `camt053.1` and bash, zsh and fish completions from the Click definitions at build time; ship them in the sdist and the Docker image                   | `make man` produces `camt053.1` and a CI diff against `camt053 --help` passes                     |
| P2.4 camt.110 and camt.111 (ROADMAP v0.0.9)                                                              | Modified: proposed Cut from this family by D4 | Open    | Remove the item from `ROADMAP.md` once D4 names pacs008 or camt-exceptions                                                                                      | `grep -c 'camt.110' ROADMAP.md` returns 0 and the owning plan lists the item                      |
| P2.5 Frozen classification and binding compatibility policy (ROADMAP v0.1.0)                             | Kept                                          | Open    | Freeze the P1.1 table's taxonomy; publish a per-API compatibility policy enforced by P1.3                                                                       | `docs/POLICIES.md` names the policy and P1.3 is required in all six                               |
| P2.6 Streaming benchmarks on real MR2026 statements (ROADMAP v0.0.9)                                     | Added: in the ROADMAP, not in plan 1          | Blocked | Re-run the streaming and back-pressure benchmarks on real T2 RTGS MR2026 statements                                                                             | Numbers dated in `docs/BENCHMARKS.md`; blocked until a statement can be committed under a licence |
| P2.7 Second maintainer (ROADMAP v0.0.8)                                                                  | Kept                                          | Blocked | Name a second maintainer in `MAINTAINERS.md`; turn on one required review                                                                                       | `MAINTAINERS.md` lists two people; blocked on a person                                            |
| P2.8 ROADMAP v0.0.8 deliveries (MCP HTTP and SSE, NetSuite and SAP S/4HANA targets, 20 or more examples) | Kept                                          | Done    | Shipped before plan 1                                                                                                                                           | **Done by 2026-11-29.** mcp README "Transports"; `export_journal.py`; 28 files in `examples/`     |
| P2.9 Cliff lessons-learned post (ROADMAP v0.0.9)                                                         | Kept                                          | Dropped | Not written: the rule was postponed; P0.4 carries the docs change                                                                                               | Nothing to check; dropped 2026-11-29                                                              |

### Item Detail

#### P0.1. Close the Alerts and Dependency PRs (WP-S1)

- **Problem:** F1, F18, F20. 30 filelock alerts in mt942 on
  `requirements/audit.txt` though `main` pins 4.3.3 (#74); 20 open dependency
  PRs (core #219, #226 to #230; mt940 #39, #44; mt942 #59;
  lsp #132, #139, #140, #141; mcp #177 to #181; writer-xlsx #37, #42);
  `pyproject.toml:73` caps cryptography below 51.
- **Change:** fold each member's PRs into its `feat/v0.0.28` branch (or 0.0.27
  if not yet tagged, per D6); for mt942, trigger the dependency graph again and,
  if the alerts persist against 4.3.3, dismiss them as "fix started" with
  the #74 link; widen `cryptography` to `>=50.0.0,<52` after `make check` with
  the `api` extra passes on 51.0.1; close superseded PRs.
- **Files:** each member's `pyproject.toml`, `poetry.lock`, `requirements/*.in`,
  `requirements/*.txt`, `CHANGELOG.md`.
- **Interface:** none.

```toml
cryptography = {version = ">=50.0.0,<52", optional = true}
```

- **Test first:** `pip-audit -r requirements/audit.txt` in mt942 reports nothing
  (already true), while the alerts API reports 30; the check that must turn is
  the API count.
- **Done when:** the alerts API returns 0 for all six and no Dependabot PR is
  older than 7 days.
- **Gate:** `Dependency Audit` (required) and P1.2's schedule.
- **Breaking:** none.
- **Rollback:** revert the merge; restore the `<51` ceiling if an `api` test
  fails.
- **Effort:** S · **Depends on:** D6 · **Owner:** Sebastien Rousseau

#### P0.2. Release 0.0.27 Across the Family (WP-S1, Part)

- **Problem:** F7, F16. 0.0.27 is merged and dated 2026-12-06 in the core's
  CHANGELOG but untagged; Suite Consistency has failed daily since 2026-12-07;
  downstream users (pain001's `camt` extra included) still get 0.0.26 without
  the filelock floors.
- **Change:** set the `[0.0.27]` date to the tag day in every member; tag
  `v0.0.27` signed in the core, wait for PyPI, then mt940, mt942, writer-xlsx,
  lsp, mcp; titles `<member> 0.0.27`; notes in the house format.
- **Files:** `CHANGELOG.md` in each member (date only).
- **Interface:** none new; the 0.0.27 CHANGELOG lists the changes.

```console
git tag -s v0.0.27 -m "camt053 v0.0.27" && git push origin v0.0.27
gh release view v0.0.27 --json name --jq .name   # camt053 0.0.27
```

- **Test first:** today's Suite Consistency failure (run 48245939642) is the
  failing check.
- **Done when:** all six show `v0.0.27` on GitHub and PyPI and `python3
  scripts/check_suite_consistency.py` exits 0.
- **Gate:** `Suite Consistency` (daily) and `release.yml`'s post-publish check.
- **Breaking:** none in 0.0.27 (CHANGELOG "Changed" and "Security" only).
- **Rollback:** yank 0.0.27 on PyPI only if installs break; tags stay.
- **Effort:** S · **Depends on:** D6, P0.1 for alerts that block a release ·
  **Owner:** Sebastien Rousseau

#### P0.3. Readiness Check Follows the Deferral (WP-R1)

- **Problem:** F2, F19. `cbpr_readiness.py:55` hard-codes `CBPR_CUTOVER_DATE =
  "2026-11-16"`; `:259-265` builds an `error` for every unstructured-only
  address; `profiles/v13.py:103-104` raises `CAMT.MR2026.UNSTRUCTURED_ADDRESS`
  as `ERROR`; mcp `server.py:602`, `:625` repeat the date; seven test assertions
  pin it.
- **Change:** `camt053/compliance/rules.toml` holds each dated rule (rule ID,
  scheme, effective date or none, source URL, retrieved, `review_by`); the
  checker and profiles read it; with no published date the address finding is a
  `warning` carrying the rule ID and the postponement source; `strict=True`
  restores `error`; `cutover_date` becomes nullable; MCP and LSP read the same
  registry; `CBPR_CUTOVER_DATE` stays one release, deprecated.
- **Files:** `camt053/compliance/cbpr_readiness.py`,
  `camt053/compliance/rules.toml` (new), `camt053/profiles/v13.py`,
  `camt053/profiles/v14.py`, `camt053/api/app.py`,
  `tests/test_cbpr_readiness.py`, `tests/test_api.py`, `tests/test_cli.py`; in
  mcp `camt053_mcp/server.py` and its tests.
- **Interface:**

```python
def check_cbpr_readiness(xml: str, *, strict: bool = False, today: date | None = None) -> dict[str, Any]: ...
# result["cutover_date"] is None while no date is published; result["rules"] lists rule IDs and sources
```

- **Test first:** `test_unstructured_address_is_warning_after_deferral` asserts
  severity `warning` and `cbpr_ready is True` for an AdrLine-only
  camt.053.001.08; it fails at `8f96129`.
- **Done when:** the test passes; the same fixture under `strict=True` yields
  one `error`; `grep -rn '2026-11-16' camt053 camt053-mcp/camt053_mcp` matches
  only `rules.toml`.
- **Gate:** `Test (all)` (required in core and mcp).
- **Breaking:** yes, output: fewer errors and a nullable `cutover_date`.
  CHANGELOG "Changed (breaking)"; no symbol removed in 0.0.28.
- **Rollback:** revert; the stricter output returns.
- **Effort:** M · **Depends on:** D2 · **Owner:** Sebastien Rousseau

#### P0.4. Docs and camt053.com on the Deferral (WP-R2)

- **Problem:** F3. `docs/version-matrix.md:23`, `:56`; `ROADMAP.md:11` and the
  v0.0.9 block; `README.md:196`; `api/app.py:205`; the June post;
  `docs/posts/HACKER-NEWS-SUBMISSION.md:49`.
- **Change:** generate the version matrix rows from P0.3's registry and P1.1's
  table; add "Update: Swift postponed this change" with the source to the June
  post without rewriting it; rewrite the ROADMAP status at 0.0.28 and drop the
  cliff post and, per D4, camt.110 and camt.111; rename the capability.
- **Files:** `docs/version-matrix.md`,
  `docs/posts/2026-06-22-shipping-camt053-v006-for-the-november-2026-cliff.md`,
  `ROADMAP.md`, `README.md`, `camt053/api/app.py`, `tests/test_docs_dates.py`
  (new).
- **Interface:** URLs unchanged.

```text
tests/test_docs_dates.py: every ISO date in docs/*.md, README.md and ROADMAP.md is in rules.toml, CHANGELOG.md or a post's own date
```

- **Test first:** `test_docs_dates.py` fails today on "14-16 November 2026" in
  `docs/version-matrix.md`.
- **Done when:** the test passes and the live page no longer contains "Rejected
  post-cliff".
- **Gate:** `Build docs` and `Test (all)` (required).
- **Breaking:** none.
- **Rollback:** revert the docs commit; the site rebuilds on the next push.
- **Effort:** S · **Depends on:** P0.3, D4 · **Owner:** Sebastien Rousseau

#### P0.5. Stale Metadata and the mcp Stability Section (WP-H1)

- **Problem:** F6, F15. mcp description "19 tools" (24 in code); `ROADMAP.md:15`
  "written at v0.0.7" and its MCP line "19 tools, 3 resources, 4 prompts";
  version matrix heading "suite v0.0.6 / v0.0.7"; mcp README without "Stability
  guarantees".
- **Change:** `gh repo edit sebastienrousseau/camt053-mcp --description` with
  the count; add the family "Stability guarantees" section to the mcp README;
  extend `check_suite_consistency.py` (shared copy, all six) to compare the
  description's tool count with `@server.tool` occurrences and to require the
  section.
- **Files:** `camt053-mcp/README.md`, `scripts/check_suite_consistency.py` in
  all six, `ROADMAP.md`, `docs/version-matrix.md`.
- **Interface:** none.

```console
gh repo edit sebastienrousseau/camt053-mcp --description "... 24 tools, CBPR+ and HVPS+ readiness checks ..."
```

- **Test first:** the extended consistency script fails today on "19 tools".
- **Done when:** the script passes in all six.
- **Gate:** `Suite Consistency` (daily).
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** S · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P0.6. This Plan in the Repository (WP-D1)

- **Problem:** plan 1 existed only as an artifact; the standard makes the
  repository copy the source.
- **Change:** add `docs/IMPLEMENTATION-PLAN.md` (this file) and keep the
  artifact rendering in step; each member README links it (a later step).
- **Files:** `docs/IMPLEMENTATION-PLAN.md`.
- **Interface:** none.

```text
docs/IMPLEMENTATION-PLAN.md  <->  https://claude.ai/artifact/F6MyDMoj1HTYG9bd4bSh8m
```

- **Test first:** not applicable (a document); `Build docs` with `-W` must stay
  green with the new file.
- **Done when:** the pull request from `docs/plan-standard` is merged and the
  six READMEs link the file.
- **Gate:** `Build docs` (required).
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** S · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P0.7. Required Checks That Can Fail

- **Problem:** F17. `Performance Benchmarks` (`ci.yml:287-292`) and `Mutation
  Testing (advisory)` (`ci.yml:336-338`) are required contexts but
  `continue-on-error: true`; the benchmark threshold is `mean:200%`
  (`ci.yml:313`).
- **Change:** drop `continue-on-error` from the performance job and set
  `--benchmark-compare-fail=mean:25%` (or the value `docs/BENCHMARKS.md` defends
  from three baseline runs); either run mutmut on changed modules with a stated
  kill-rate floor, or remove `Mutation Testing (advisory)` from the required
  contexts and keep it advisory.
- **Files:** `.github/workflows/ci.yml`, `docs/BENCHMARKS.md`,
  `.benchmarks/baseline/0001_baseline.json`; branch protection (owner).
- **Interface:** none.

```yaml
performance:
  name: Performance Benchmarks
  # no continue-on-error
  run: pytest tests/test_benchmarks.py -m perf --benchmark-compare-fail=mean:25%
```

- **Test first:** a throwaway branch adding `time.sleep` to the parse path keeps
  the check green today; after the change it turns red.
- **Done when:** the reintroduction branch is red and the threshold is
  documented.
- **Gate:** `Performance Benchmarks` (required).
- **Breaking:** none.
- **Rollback:** restore the threshold; never restore `continue-on-error` on a
  required check.
- **Effort:** S · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P1.1. Classify Every Bundled Revision From One Table (WP-V1)

- **Problem:** F4, F5. `schema_version.py:82-105` lists 7 current and 18
  deprecated revisions; 17 of 42 bundled XSDs fall to "unknown"; the deprecation
  claim has no source.
- **Change:** one table (`camt053/schema_versions.toml`) drives the constants,
  the README table (`README.md:192`, `:238`, `:297`) and the version matrix;
  under D5 option A every bundled revision is current unless a row cites a
  deprecation; "Rejected post-cliff" becomes "Not accepted in CBPR+ (CBPR+ uses
  .001.08)" with its source; a script regenerates the tables and CI fails on a
  hand edit.
- **Files:** `camt053/schema_version.py`, `camt053/schema_versions.toml` (new),
  `scripts/gen_version_tables.py` (new), `README.md`, `docs/version-matrix.md`,
  `tests/test_schema_version.py`.
- **Interface:**

```python
classify_schema_version("camt.053.001.12")  # "current" (was "unknown")
```

- **Test first:** a parametrised test over `camt053/xsd/*.xsd` asserting the
  classification is not "unknown"; fails for 17 files today.
- **Done when:** the test passes and the README table diff check is green.
- **Gate:** `Test (all)` (required).
- **Breaking:** output: `classify_schema_version` changes for 17 revisions.
  CHANGELOG "Changed (breaking)".
- **Rollback:** revert.
- **Effort:** S · **Depends on:** D5 · **Owner:** Sebastien Rousseau

#### P1.2. Re-Audit `main` Weekly (WP-G1)

- **Problem:** F8. `ci.yml` runs on push and pull request only (`ci.yml:3-6`);
  the audit (`:219-258`) now covers every requirement set.
- **Change:** a `schedule` trigger (`cron: "0 5 * * 1"`) limited to the audit
  job in all six; a red scheduled run opens an issue.
- **Files:** `.github/workflows/ci.yml` (or a new `audit.yml`) in each member.
- **Interface:** none.

```yaml
on:
  schedule:
    - cron: "0 5 * * 1"
```

- **Test first:** a `workflow_dispatch` run against a branch that pins a
  known-vulnerable filelock 4.2.9 in `requirements/audit.txt` fails.
- **Done when:** `gh run list -e schedule` shows the weekly audit in all six.
- **Gate:** the scheduled job and its issue.
- **Breaking:** none.
- **Rollback:** remove the schedule.
- **Effort:** S · **Depends on:** P0.1 · **Owner:** Sebastien Rousseau

#### P1.3. API and Output Breakage Check (WP-G2)

- **Problem:** F10. README "Stability guarantees" (`README.md:445`) and
  AGENTS.md invariant 4 make output the breaking axis; pain001 depends on it
  (D12); no job checks it.
- **Change:** `griffe check camt053 --against v<last tag>` plus golden files for
  `parse` JSON, `entries --format json`, CSV columns and one reversal per
  revision; a difference needs a CHANGELOG "breaking" line or the job fails; the
  same in each member.
- **Files:** `.github/workflows/ci.yml`, `Makefile` (`make api-check`),
  `tests/golden/` (new), `scripts/check_breaking.py` (new).
- **Interface:** none for callers.

```console
make api-check   # griffe check camt053 --against v0.0.27 && pytest tests/golden
```

- **Test first:** a branch renaming a public function in `camt053.services`
  fails the job.
- **Done when:** `API compatibility` is a required check in all six.
- **Gate:** `API compatibility` (to be required).
- **Breaking:** none.
- **Rollback:** remove the job.
- **Effort:** M · **Depends on:** P0.2 (a tag to compare against) · **Owner:**
  Sebastien Rousseau

#### P1.4. Prove the Bundled XSDs Are the ISO Publications (WP-C1)

- **Problem:** F11. 42 XSDs in `camt053/xsd/` with no recorded origin; AGENTS.md
  section 4 says they are verbatim.
- **Change:** `camt053/xsd/SHA256SUMS` with source URL and retrieval date per
  file; `scripts/verify_xsd_provenance.py` checks the sums in CI; a monthly job
  re-downloads from the ISO 20022 catalogue and diffs.
- **Files:** `camt053/xsd/SHA256SUMS` (new), `scripts/verify_xsd_provenance.py`
  (new), `.github/workflows/ci.yml`.
- **Interface:** none.

```text
<sha256>  camt.053.001.14.xsd  https://www.iso20022.org/...  retrieved 2026-12-xx
```

- **Test first:** the verify script fails today (no manifest).
- **Done when:** `schemas-provenance` passes and is required.
- **Gate:** `schemas-provenance` (to be required).
- **Breaking:** none, unless a schema differs; that would be its own finding.
- **Rollback:** remove the job.
- **Effort:** S · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P1.5. Standard Files, Docs Lint and Best Practices Silver (WP-H2)

- **Problem:** F9, F12, F21.
- **Change:** add the missing files per member (F9), adapted from the core;
  `REUSE.toml` and `LICENSES/` in core and lsp; publish `KEYS.asc` with a
  verification note in `SECURITY.md`; `.editorconfig` and `.devcontainer/` in
  all six; a docs-lint job with markdownlint, codespell and `sphinx-build -b
  linkcheck`; complete the Silver questionnaire for core and mcp and passing for
  the loaders and writer; add the file list to `check_suite_consistency.py`.
- **Files:** root files in each member; `.github/workflows/docs.yml`;
  `scripts/check_suite_consistency.py`.
- **Interface:** none.

```console
reuse lint && markdownlint '**/*.md' && codespell && sphinx-build -b linkcheck docs _linkcheck
```

- **Test first:** the extended consistency check fails today, listing F9's
  files.
- **Done when:** the check passes, `reuse lint` passes in all six, and Scorecard
  CII is at least 7 in all six.
- **Gate:** `Suite Consistency`, a `REUSE` job and `docs-lint` (to be required).
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** M · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P2.1. Shared Fixtures With bankstatementparser (WP-C2)

- **Problem:** F14. Two readers, no shared evidence; D3 waits on it.
- **Change:** a fixture set (published usage-guideline samples where licences
  allow, plus synthetic files per revision) run through both readers;
  `scripts/compare_readers.py` reports field-level differences.
- **Files:** `tests/fixtures/shared/` (new), `scripts/compare_readers.py` (new),
  `docs/reader-comparison.md` (new).
- **Interface:** none.

```console
python scripts/compare_readers.py tests/fixtures/shared --report docs/reader-comparison.md
```

- **Test first:** the script exits non-zero while any difference is unexplained.
- **Done when:** a dated report is committed and D3 is answered.
- **Gate:** a scheduled comparison job.
- **Breaking:** none here; D3's outcome may be.
- **Rollback:** remove the job.
- **Effort:** M · **Depends on:** P1.1 · **Owner:** Sebastien Rousseau

#### P2.2. camt053.com Current and Machine-Readable (WP-T1)

- **Problem:** F13. `llms.txt` 404; the June cliff post is still featured.
- **Change:** generate `llms.txt` from the Sphinx toctree; feature the version
  matrix and the readiness page.
- **Files:** `docs/conf.py`, `docs/index.rst`, `.github/workflows/docs.yml`.
- **Interface:** new URL `https://camt053.com/llms.txt`.

```console
curl -o /dev/null -w '%{http_code}' https://camt053.com/llms.txt   # 200
```

- **Test first:** a docs job step that fails when `_site/llms.txt` is absent.
- **Done when:** the URL returns 200.
- **Gate:** `Build docs` (required).
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** S · **Depends on:** P0.4 · **Owner:** Sebastien Rousseau

#### P2.3. Generated CLI Manpage and Completions

- **Problem:** F23; REPO-STANDARD C3 asks for generated manpages and
  completions.
- **Change:** generate `camt053.1` from the Click definitions (`click-man` or a
  small script) and completions through Click's `_CAMT053_COMPLETE`; include
  them in the sdist and the Docker image; a CI check diffs the manpage's options
  against `--help`.
- **Files:** `scripts/gen_man.py` (new), `Makefile` (`make man`),
  `pyproject.toml` (sdist includes), `Dockerfile`.
- **Interface:** new files only.

```console
make man && man ./build/man/camt053.1
```

- **Test first:** a test that fails when an option in `camt053 --help` is
  missing from `camt053.1`.
- **Done when:** the test passes in CI.
- **Gate:** `Test (all)` (required).
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** S · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P2.4. camt.110 and camt.111 (ROADMAP v0.0.9)

- **Problem:** the ROADMAP promises FI-to-FI exception messages outside the
  bank-to-customer scope; D4 is open.
- **Change:** once D4 is answered, remove the item from `ROADMAP.md` and record
  the owner (pacs008 or camt-exceptions).
- **Files:** `ROADMAP.md`.
- **Interface:** none.

```text
ROADMAP.md v0.0.9: camt.110 / camt.111 -> moved to <owner> (D4)
```

- **Test first:** not applicable (a document).
- **Done when:** `grep -c 'camt.110' ROADMAP.md` returns 0.
- **Gate:** `Build docs`.
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** S · **Depends on:** D4 · **Owner:** Sebastien Rousseau

#### P2.5. Frozen Classification and Binding Compatibility Policy (ROADMAP v0.1.0)

- **Problem:** the ROADMAP's v0.1.0 goal (Q1 2027) has no gate yet.
- **Change:** freeze P1.1's taxonomy (a current-to-deprecated move is a minor
  bump after 0.1.0); write the per-API compatibility policy in
  `docs/POLICIES.md`, enforced by P1.3.
- **Files:** `docs/POLICIES.md`, `camt053/schema_versions.toml`, `README.md`
  "Stability guarantees".
- **Interface:** policy text.

```text
docs/POLICIES.md: "Compatibility policy" per surface (Python, CLI, REST, MCP, LSP)
```

- **Test first:** P1.3's golden tests are the executable form; a taxonomy change
  without a CHANGELOG line fails them.
- **Done when:** the policy is published and P1.3 is required in all six.
- **Gate:** `API compatibility`.
- **Breaking:** none by itself.
- **Rollback:** revert the policy text.
- **Effort:** S · **Depends on:** P1.1, P1.3 · **Owner:** Sebastien Rousseau

#### P2.6. Streaming Benchmarks on Real MR2026 Statements (ROADMAP v0.0.9)

- **Problem:** benchmarks use synthetic statements; no real T2 RTGS MR2026
  statement is available under a licence that allows a fixture.
- **Change:** when one is, add it (or a structurally faithful anonymised copy)
  and re-run the streaming and back-pressure benchmarks.
- **Files:** `tests/fixtures/mr2026/`, `tests/test_benchmarks.py`,
  `docs/BENCHMARKS.md`.
- **Interface:** none.

```console
pytest tests/test_benchmarks.py -m perf -k mr2026 --benchmark-only
```

- **Test first:** not applicable until a fixture exists.
- **Done when:** dated numbers are in `docs/BENCHMARKS.md`.
- **Gate:** `Performance Benchmarks` (after P0.7).
- **Breaking:** none.
- **Rollback:** remove the fixture.
- **Effort:** S · **Depends on:** a statement source · **Owner:** Sebastien
  Rousseau

#### P2.7. Second Maintainer (ROADMAP v0.0.8)

- **Problem:** one maintainer caps Code-Review, Branch-Protection and Best
  Practices Gold (section 5 ceilings).
- **Change:** name a second maintainer in `MAINTAINERS.md`; then require one
  review on `main`.
- **Files:** `MAINTAINERS.md`, `GOVERNANCE.md`; branch protection.
- **Interface:** none.

```text
MAINTAINERS.md: two named maintainers
```

- **Test first:** not applicable.
- **Done when:** branch protection requires one approving review.
- **Gate:** branch protection.
- **Breaking:** none.
- **Rollback:** not needed.
- **Effort:** S once a person exists · **Depends on:** a person · **Owner:**
  Sebastien Rousseau

#### P2.9. Cliff Lessons-Learned Post (ROADMAP v0.0.9)

- **Problem:** the post assumed the November 2026 cliff happened; it was
  postponed.
- **Change:** none; dropped. P0.4 carries the documentation change and P0.4's
  banner tells readers of the June post.
- **Files:** none.
- **Interface:** none.

```text
none
```

- **Test first:** not applicable.
- **Done when:** not applicable (Dropped 2026-11-29 in plan 1).
- **Gate:** none.
- **Breaking:** none.
- **Rollback:** reopen if Swift sets a date and the change happens.
- **Effort:** none · **Depends on:** none · **Owner:** Sebastien Rousseau

### Release Map

| Release        | Phase  | Items                              | Breaking                                 | Categories Lifted                                                                  | Target                                   |
| -------------- | ------ | ---------------------------------- | ---------------------------------------- | ---------------------------------------------------------------------------------- | ---------------------------------------- |
| 0.0.27         | P0     | P0.2 (already merged: P0.1 part)   | No                                       | Product, DX and Observability; Security and Supply Chain                           | Next (2026-12)                           |
| 0.0.28         | P0, P1 | P0.1, P0.3, P0.4, P0.5, P0.7, P1.1 | Yes: readiness and classification output | Architecture and Features; Verification and Reliability; Performance and Resources | 2026-12 to 2027-01                       |
| 0.0.29         | P1     | P1.2, P1.3, P1.4, P1.5             | No                                       | Security and Supply Chain; Verification and Reliability                            | 2027-01                                  |
| 0.0.30         | P2     | P2.1, P2.2, P2.3, P2.4             | No (D3 may add one later)                | Architecture and Features; Product, DX and Observability                           | 2027-02 (Inferred)                       |
| 0.1.0          | P2     | P2.5                               | Policy only                              | Verification and Reliability                                                       | Q1 2027 (ROADMAP)                        |
| When unblocked | P2     | P2.6, P2.7                         | No                                       | Performance and Resources; ceilings                                                | After a statement source; after a person |

Plan 1's map (0.0.27 M1, 0.0.28 M2, 0.0.29 M3) is Modified: D6 splits M1 so the
merged hygiene ships first, and the readiness, docs and classification work
moves to 0.0.28. Every release clears the hygiene gate first, ships all six
members in the family order, and passes the 12 required checks. Dependencies:
P0.3 before P0.4 and P2.2; P0.2 before P1.3; P1.1 before P2.1 and P2.5; P1.3
before P2.5.

**This week:** (1) answer D6 and tag 0.0.27 across the six members (P0.2); (2)
clear mt942's alerts and fold the open Dependabot PRs (P0.1); (3) answer D2 and
write P0.3's failing test.

## 8. Risks and Trade-offs

| Risk or Trade-off                                                                                  | Likelihood | Impact | Mitigation                                                                                                            | Trigger to Act                                          |
| -------------------------------------------------------------------------------------------------- | ---------- | ------ | --------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------- |
| Swift publishes a revised date that differs from what the code and docs say                        | High       | Medium | Dates only in `rules.toml` with `review_by` (P0.3); the docs test (P0.4)                                              | A Swift or market-infrastructure notice with a new date |
| Lockstep cost: six releases for one core fix, and a merged branch that sits untagged (F16)         | Medium     | Medium | Batch fixes per release; tag within a week of the last merge; Suite Consistency red for two days is a release trigger | Suite Consistency red on two consecutive days           |
| D3 chooses bankstatementparser as the reader and camt053's parser becomes a thin layer             | Medium     | High   | Decide from P2.1's evidence; keep the XSD and profile layer either way                                                | D3 answered                                             |
| A pain001 user breaks on a camt053 output change (D12), for example P0.3's nullable `cutover_date` | Medium     | Medium | P1.3's breakage job; CHANGELOG "Changed (breaking)"; ship P0.3 and P1.1 together in 0.0.28                            | pain001 CI red after a camt053 release                  |
| Stale Dependabot alerts (F18) hide a real one in the same repository                               | Low        | Medium | Dismiss stale alerts with evidence; weekly audit (P1.2) as the independent check                                      | An alert whose manifest version is already patched      |
| Removing `continue-on-error` makes the benchmark job flaky on shared runners                       | Medium     | Low    | Threshold from three baseline runs; compare means, not single runs; re-run once before failing                        | Two red runs on unchanged code in a week                |
| Widening `cryptography` to `<52` admits an incompatible release                                    | Low        | Medium | `make check` with the `api` extra on the new version before widening (P0.1)                                           | An `api` test fails on 51.x                             |

## 9. Not to Build

- **Cut** camt.110 and camt.111 in this family (P2.4): FI-to-FI exception
  messages sit outside the bank-to-customer scope the README draws; D4 hands
  them to pacs008 or camt-exceptions.
- **Cut** the cliff lessons-learned post (P2.9): the rule was postponed.
- **Cut** MCP-layer work for `camt053-mcp` (passmcp shadowing and idempotency
  findings, catalogue budget): the ISO 20022 MCP Servers plan, WP-Q1 and WP-Q3.
- **Cut** `camt-exceptions` (camt.056 and camt.029, not in lockstep): covered by
  the ISO 20022 MCP Servers plan. Observation passed on (F22): its PyPI homepage
  `https://camt-exceptions.com` is unregistered on 2026-12-09.
- **Cut** `reconcile-mcp` and `bankstatementparser`: their own plans.

**Unchanged and still out of scope:** a camt.05x writer from raw data, a
real-time gateway and a bundled UI (ROADMAP "Beyond v0.1.0"); a hosted statement
service; telemetry on by default; lock-in to one ERP.

## 10. Definition of Done

The plan is complete when:

- every Engineering Scorecard category and every Repository Standard category
  meets its 10/10 bar on the default branch;
- every bar's gate is a required status check;
- the last two releases kept every category (no waivers);
- every claim in the README and docs points to the test or benchmark that proves
  it;
- the ceilings in section 5 are lifted or still recorded with their reason.

## 11. Method and Evidence

- **Read:** plan 1 (artifact `721f9533`, version `1795959470-476a`) in full;
  `AGENTS.md`, `README.md`, `CHANGELOG.md`, `ROADMAP.md`, `pyproject.toml`,
  `complexity-baseline.json`, `docs/` listing, `docs/version-matrix.md`,
  `docs/conf.py`, `docs/index.rst`, `camt053/compliance/cbpr_readiness.py`,
  `camt053/schema_version.py`, `camt053/profiles/v08.py`, `v13.py`,
  `.github/workflows/ci.yml`, `docs.yml`, `release.yml`, at `8f96129` on
  2026-12-09; `camt053-mcp` `camt053_mcp/server.py` and `README.md` at
  `2129f1c`; root listings of the five members; `standards/REPO-STANDARD.md` and
  `IMPLEMENTATION-PLAN-TEMPLATE.md`.
- **Not done:** the five members' test suites were not run (their CI is green at
  the HEADs in section 12); mutation testing, fuzzing, the perf and stress
  markers were not run locally; Swift's own pages returned 403, so the
  postponement rests on Clearstream's notice and secondary commentary; the
  bundled XSDs were not compared with the ISO downloads (P1.4); no Lighthouse or
  accessibility run on camt053.com; pain001, pacs008, bankstatementparser and
  ISO 20022 MCP Servers plans were not re-read (their references are carried
  from plan 1).

| Command                                                                                                            | Result                                                                                                                                                                                                                                                                               | Date       |
| ------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------- |
| `git fetch && git pull --ff-only` (clean tree on `main`)                                                           | already up to date at `8f96129`                                                                                                                                                                                                                                                      | 2026-12-09 |
| `poetry install --all-extras --with dev,docs`; `make check`                                                        | pass in 62 s: versions agree (0.0.27), ruff and black clean, mypy "no issues found in 49 source files", bandit "No issues identified", "complexity: 19 baselined offenders, none worse", 692 passed and 10 deselected, coverage 100% (2,144 statements, 478 branches), examples pass | 2026-12-09 |
| `poetry run pip-audit`; `pip-audit -r requirements/{docs,audit,build}.txt --no-deps --disable-pip`                 | "No known vulnerabilities found" in all four                                                                                                                                                                                                                                         | 2026-12-09 |
| `gh release view --json tagName,publishedAt,name` (six repos)                                                      | v0.0.26 everywhere, 2026-11-09; core titled `camt053 0.0.26`                                                                                                                                                                                                                         | 2026-12-09 |
| `gh run list --branch main --limit 10` (six repos)                                                                 | core: CI, Docs, CodeQL, Scorecard success at `8f96129`; Suite Consistency failure 12-07, 08, 09. Members: all success                                                                                                                                                                | 2026-12-09 |
| `gh run view 48245939642 --log-failed`                                                                             | "camt053: tree is 0.0.27 but PyPI has 0.0.26"                                                                                                                                                                                                                                        | 2026-12-09 |
| `gh api "repos/sebastienrousseau/<repo>/{dependabot,code-scanning,secret-scanning}/alerts?state=open" --jq length` | core 0, 0, 0; mt942 30, 0, 0; others 0, 0, 0                                                                                                                                                                                                                                         | 2026-12-09 |
| `gh api repos/sebastienrousseau/camt053-loader-mt942/dependency-graph/sbom`                                        | filelock 4.3.3 and 4.2.9 listed                                                                                                                                                                                                                                                      | 2026-12-09 |
| `gh issue list`, `gh pr list` (six repos)                                                                          | 0 issues; 20 open PRs (core 6, mcp 5, lsp 4, mt940 2, writer-xlsx 2, mt942 1)                                                                                                                                                                                                        | 2026-12-09 |
| `gh pr list --state merged --search "merged:>=2026-11-29"` (six repos)                                             | 20: core #221, #223, #225; mt940 #41 to #43; mt942 #68, #73 to #76; lsp #134, #136, #138; mcp #174 to #176; writer-xlsx #39 to #41                                                                                                                                                   | 2026-12-09 |
| `gh api repos/sebastienrousseau/<repo>/compare/v0.0.26...main --jq .ahead_by`                                      | core 19, mt940 14, mt942 17, lsp 18, mcp 21, writer-xlsx 14                                                                                                                                                                                                                          | 2026-12-09 |
| `gh api repos/sebastienrousseau/camt053/branches/main/protection`                                                  | 12 required contexts (Performance Benchmarks and Mutation Testing among them), signatures required, admins enforced, 0 reviews; mt940 9, mt942 8, lsp 8, mcp 9, writer-xlsx 9                                                                                                        | 2026-12-09 |
| `curl -s https://api.securityscorecards.dev/projects/github.com/sebastienrousseau/<repo>`                          | core 8.3, mcp 8.3, lsp 8.4, mt940 8.6, mt942 8.6, writer-xlsx 8.6 (runs of 2026-12-07)                                                                                                                                                                                               | 2026-12-09 |
| `find camt053 -name '*.py'`, `find tests ...`, `wc -l`                                                             | 49 modules, 10 packages, 9,615 lines; 50 test files, 9,454 lines, 628 test functions                                                                                                                                                                                                 | 2026-12-09 |
| `grep -c '@server.tool' camt053_mcp/server.py` (mcp at `2129f1c`)                                                  | 24                                                                                                                                                                                                                                                                                   | 2026-12-09 |
| `grep -n continue-on-error .github/workflows/ci.yml`                                                               | lines 292 and 338                                                                                                                                                                                                                                                                    | 2026-12-09 |
| `curl -s https://camt053.com/version-matrix.html \| grep -o 'Rejected post-cliff'`                                 | 1 match; "suite v0.0.6 / v0.0.7" 2 matches                                                                                                                                                                                                                                           | 2026-12-09 |
| `curl -o /dev/null -w '%{http_code}' https://camt053.com/llms.txt`; `curl -sI https://camt053.com/`                | 404; 200, last-modified 2026-12-06                                                                                                                                                                                                                                                   | 2026-12-09 |
| pypistats.org recent API (six packages, plus bankstatementparser, mt-940, pain001, sepaxml)                        | as in sections 1 and 4                                                                                                                                                                                                                                                               | 2026-12-09 |
| `gh api repos/<owner>/<repo>` for four comparison repositories                                                     | stars and last push as in section 4                                                                                                                                                                                                                                                  | 2026-12-09 |
| `curl https://rdap.verisign.com/com/v1/domain/camt-exceptions.com`; `dig camt-exceptions.com`                      | 404; no records                                                                                                                                                                                                                                                                      | 2026-12-09 |
| `sphinx-build -b html -W docs _site` with this file added                                                          | "build succeeded" after adding `orphan: true` front matter (the convention of `docs/posts/HACKER-NEWS-SUBMISSION.md`); without it, `toc.not_included` fails `-W`                                                                                                                     | 2026-12-09 |

## 12. Family Members

| Repository                               | Role                                                  | Latest Release                                                                                                          | Plan Coverage                                                                                               |
| ---------------------------------------- | ----------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| `sebastienrousseau/camt053`              | Lead: library, CLI, REST API and the camt053.com site | v0.0.26 (2026-11-09); `main` at `8f96129`, 19 commits ahead; CI green, Suite Consistency red; 0 alerts, 0 issues, 6 PRs | This plan                                                                                                   |
| `sebastienrousseau/camt053-loader-mt940` | MT940 to camt.053 `ParsedDocument` loader             | v0.0.26 (2026-11-09); `main` at `b772b51`, 14 ahead; CI green; 0 alerts, 0 issues, 2 PRs                                | This plan; README does not link it yet                                                                      |
| `sebastienrousseau/camt053-loader-mt942` | MT942 to camt.052 loader                              | v0.0.26 (2026-11-09); `main` at `d05afb4`, 17 ahead; CI green; 30 Dependabot alerts, 0 issues, 1 PR                     | This plan; README does not link it yet                                                                      |
| `sebastienrousseau/camt053-lsp`          | LSP server for reversing-entry data files             | v0.0.26 (2026-11-09); `main` at `2f4b079`, 18 ahead; CI green; 0 alerts, 0 issues, 4 PRs                                | This plan; README does not link it yet                                                                      |
| `sebastienrousseau/camt053-mcp`          | MCP server (24 tools)                                 | v0.0.26 (2026-11-09); `main` at `2129f1c`, 21 ahead; CI green; 0 alerts, 0 issues, 5 PRs                                | This plan for suite items; MCP-layer quality in the ISO 20022 MCP Servers plan; README does not link it yet |
| `sebastienrousseau/camt053-writer-xlsx`  | Excel writer for parsed statements                    | v0.0.26 (2026-11-09); `main` at `896da5f`, 14 ahead; CI green; 0 alerts, 0 issues, 2 PRs                                | This plan; README does not link it yet                                                                      |

## 13. Sources

Repository facts read on 2026-12-09 at `8f96129` (core) and the member HEADs in
section 12, with git, gh, Poetry and pip-audit. Outside sources checked on the
same day unless marked.

- Read plan 1, "camt053 Implementation Plan" (2026-11-29),
  <https://claude.ai/artifact/F6MyDMoj1HTYG9bd4bSh8m>
- Verified repositories: <https://github.com/sebastienrousseau/camt053> and the
  five members in section 12
- Verified camt053.com live pages: <https://camt053.com/> and
  <https://camt053.com/version-matrix.html>
- Read Clearstream, "c26051", accepts unstructured postal addresses until Swift
  confirms a revised date (last updated 2026-09-22),
  <https://www.clearstream.com/clearstream-en/res-library/connectivity/c26051-5582498>
- Claimed Société Générale, "Structured Addresses: Swift's Temporary
  Postponement Is No Reason to Slow Down" (revised timeline expected by December
  2026),
  <https://wholesale.banking.societegenerale.com/en/news-insights/all-news-insights/news-details/news/structured-addresses-swifts-temporary-postponement-is-no-reason-to-slow-down/>
- Unverified Swift, "Swift accepts community request to extend structured
  address migration" (HTTP 403 to automated fetch),
  <https://www.swift.com/insights/news/swift-accepts-community-request-extend-structured-address-migration-iso-20022-payment-messages>
- Unverified a revised Swift implementation date for the structured-address
  change: looked for on 2026-12-09, none found
- Verified OpenSSF Scorecard API for the six members (runs of 2026-12-07),
  <https://api.securityscorecards.dev>
- Verified pypistats.org recent downloads for the six members and four
  comparison packages, <https://pypistats.org>
- Verified GitHub API stars for `prowide/prowide-iso20022`,
  `prowide/prowide-core`, `WoLpH/mt940`, `sebastienrousseau/bankstatementparser`
- Read pain001 plan, <https://claude.ai/artifact/DGfkAAC22pEyju44kskoo7> (D6,
  D10; carried from plan 1, not re-read)
- Read pacs008 plan, <https://claude.ai/artifact/YMoDxSryKrWmPzy1Z2wn9i> (D2,
  D3; carried from plan 1, not re-read)
- Read bankstatementparser plan,
  <https://claude.ai/artifact/KLb8eynTtfV87Kj99BgZsb> (D3, WP-M5; carried from
  plan 1, not re-read)
- Read ISO 20022 MCP Servers plan,
  <https://claude.ai/artifact/PaRaVtfA49c1dX6ZbF5pbu> (scope boundary; carried
  from plan 1, not re-read)
- Read acmt001 plan, <https://claude.ai/artifact/H2Pj3DsL24vzPuRVLS6jZa> (sister
  family; carried from plan 1, not re-read)
- Claimed the end of CBPR+ MT and ISO 20022 coexistence in November 2025
  (carried from plan 1's sources, not re-checked)

## 14. Plan History

| Plan Version | Date       | Change                                                                                                                                                                                                                                                                           |
| ------------ | ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1            | 2026-11-29 | "camt053 Implementation Plan": first audit at `0d1cb83` and the member HEADs; thirteen categories averaging 6.0; WP-S1 to WP-T1, D1 to D5, DM1 to DM6, F1 to F15                                                                                                                 |
| 2            | 2026-12-09 | Rewritten to the camt053 - Plan standard; facts refreshed at 8f96129. Every WP, decision and finding carried with its old ID; DM1 to DM6 carried as D7 to D12 with the old IDs in brackets; D6, D13, F16 to F23, P0.7, P2.3 and P2.6 added; ROADMAP items P2.4 to P2.9 given IDs |
