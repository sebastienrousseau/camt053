# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.0.28] - 2026-12-31

### Added

- A manual page, `camt053(1)`. `make man` generates it from the Click
  commands, with `scripts/gen_cli_docs.py`; what the parser does not know
  (exit status, examples) is in `scripts/man_pages.py`. A test compares
  the page with `--help`, in both directions and for every command.
- `GNUmakefile`: `make install` and `make uninstall` with `PREFIX` and
  `DESTDIR` for the launcher and its page, as in pain001. `make man-check`,
  run in CI, installs into an empty folder and fails when a program has no
  page or `man` gives a warning.

### Changed

- With GNU make, `make install` is now the Unix install. For the Python
  dependencies, use `make dev` or `poetry install`.
- Dependency updates folded from Dependabot (#241, #242, #243, #244), at
  the newest version the ranges allow: fastapi 0.170.8, starlette 1.11.2
  and pygments 2.21.1 at runtime; filelock 4.7.0, httpx2 2.18.4,
  hypothesis 6.179.0, pylint 4.2.1, soupsieve 4.1.6 and
  types-jsonschema 4.26.0.20261230 for development; poetry 2.5.4 and
  filelock 4.7.0 in `requirements/build.txt`; codecov-action 7.2.0; and a
  new digest for the ClusterFuzzLite base image.

## [0.0.27] - 2026-12-06

### Changed

- The shared suite conformance file is split by theme into
  `tests/test_suite_conformance.py` (versioning, the coverage gate, the
  Python floor) and `tests/test_suite_conformance_tooling.py` (shipped
  files, toolchain, CI), each within the 500-line file ceiling and each
  with its own canonical stamp. Every assertion is unchanged;
  `_dev_spec` is split into helpers to bring it under the complexity
  ceilings, and a new check fails if either file goes missing.
- The copy also catches up with the canonical one: the release-workflow
  check accepts a published GitHub release as well as a tag push.
- Dependency updates folded from Dependabot (#214, #215, #218, #224):
  certifi 2026.11.20, fastapi 0.165.2, httpx 0.29.0, httpx2 2.18.0,
  lxml 6.2.1, opentelemetry-api 1.46.1, pydantic 2.14.4, pyyaml 6.0.4
  and uvicorn 0.55.0 at runtime; hypothesis, mutmut, packaging,
  pylint, ruff, sphinx 9, sphinx-design 0.8.0 and complexipy 9.0.0 in
  the dev and docs groups; dulwich 1.2.22, poetry 2.5.2 and virtualenv
  21.16.0 in `requirements/build.txt`; and a new digest for the
  ClusterFuzzLite base image.
- complexipy 9 scores cognitive complexity differently and raised two
  baselined functions. `build_reversal_record` moves its balance
  fields into a helper and `filter_entries` merges a nested test, with
  unchanged output; the baseline shrinks for both.
- The documentation moves from camt053.com to docs.camt053.com. The
  Docs workflow now deploys the Sphinx build to a Cloudflare Worker
  (`camt053-docs`, route `docs.camt053.com/*`; a `camt053-docs-preview`
  Worker on workers.dev for feat branches) instead of GitHub Pages, and
  its sitemap and robots.txt name the new host. camt053.com becomes the
  product site, built from `sebastienrousseau/camt053.github.io`. The
  package's homepage is https://camt053.com/ and a new documentation
  URL is https://docs.camt053.com/, in `pyproject.toml`, `CITATION.cff`,
  `camt053.constants.APP_DESCRIPTION` and the README.
- Dependency updates folded from Dependabot (#219, #226, #227, #228,
  #229, #230): codeql-action 4.39.5, cosign-installer 4.1.4,
  sbom-action 0.24.4 and scorecard-action 2.6.0; a new digest for the
  ClusterFuzzLite base image; idna 3.21, cryptography 51.0.1 (its range
  in the `api` extra raised to `<52`) and types-setuptools
  84.2.0.20261204; and cyclonedx-bom 9.0.2 in `requirements/sbom.txt`,
  where the project takes it from (#230 had added it to `poetry.lock`).

### Security

- `requirements/audit.in`, `build.in` and the dev group in
  `pyproject.toml` floor `filelock >= 4.3.0`; `audit.txt`, `build.txt`
  and `poetry.lock` carry 4.3.3 (they pinned 4.2.9), so none of the 30
  filelock advisories published on 2026-12-04 (GHSA-jcf5-mpj4-xfg8 and
  29 others, all fixed in 4.3.0) can resolve. Only filelock moved.

## [0.0.26] - 2026-11-09

### Changed (breaking)

- The REST API's web stack is the `api` extra: install
  `pip install 'camt053[api]'` to run `camt053.api.app:app`. A plain
  `pip install camt053` no longer brings fastapi, starlette, pydantic,
  uvicorn or httpx, nor the advisory floors that exist only because of
  them (anyio, cryptography, h11, idna, python-dotenv, pyyaml,
  certifi): parsing, validation and generation import none of it.
  Importing `camt053.api` without the extra raises an `ImportError`
  naming that command. The Dockerfile, CI and the deployment cookbook
  install the extra.

### Fixed

- The release SBOM (`camt053-vX.Y.Z.cdx.json`) and licence manifest
  describe camt053's runtime tree. Both tools ran from the system
  Python and described that environment instead: the 0.0.25 SBOM
  listed poetry, cyclonedx-bom and pip-licenses but not xmlschema or
  jinja2. The sbom job now names the Poetry environment's interpreter
  and fails if the SBOM misses camt053, xmlschema or jinja2, or lists
  the release tooling.

### Changed

- `jinja2`, `colorama` and `defusedxml` are ranges (`>=3.1.6,<4`,
  `>=0.4.6,<1`, `>=0.7.1,<1`) instead of exact pins, and `jsonschema`
  may go up to (not including) 5 instead of 4.27, so a package that
  depends on camt053 (pain001's `status` reads camt.052, camt.053 and
  camt.054 through it) is not held to one release of each. Every
  resolved version in `poetry.lock` stays the same.

## [0.0.25] - 2026-10-29

Released with the whole camt053 suite at 0.0.25, core first. The suite
moves together because camt053-mcp takes a development-tool update
(pytest-asyncio 1.4.1, complexipy); the library is unchanged.

### Changed

- Version 0.0.25 in `pyproject.toml`, `camt053/__init__.py`,
  `camt053/constants.py`, `CITATION.cff`, `SECURITY.md`, the README and
  the ROADMAP status line. Parsing, validation, generation and every
  JSON shape are unchanged from 0.0.24.

## [0.0.24] - 2026-10-27

Released with the whole camt053 suite at 0.0.24, core first.

### Removed

- **Python 3.10 support.** camt053 now requires Python 3.11 or newer
  (`python = ">=3.11,<4.0"`), and CI tests 3.11, 3.12, 3.13 and 3.14 on
  Linux, macOS and Windows. Python 3.10 reaches end of life in October
  2026, and current `hypothesis` releases need 3.11, which had stopped
  Dependabot from resolving the dev group. Every member of the suite
  drops 3.10 in this release. On 3.10, pip keeps installing camt053
  0.0.23.

### Changed

- `ProfileSeverity` is a `StrEnum`: `str()` and f-strings now give the
  value (`"error"`) rather than `"ProfileSeverity.ERROR"`. Equality with
  plain strings, `.value`, `ProfileFinding.to_dict()` and every JSON
  shape are unchanged.
- `poetry.lock` and the hash-pinned `requirements/*.txt` are resolved
  for 3.11 and up (`make pip-compile` now compiles for 3.11), which drops
  the 3.10-only backports (`exceptiongroup`, `tomli`) and the second
  `hypothesis`, `rpds-py` and `sphinx` lines that 3.10 needed.
- Dependencies refreshed (#188, #193, #194, #195, #196): `fastapi`
  0.161.1, `pydantic` 2.14.1, `idna` 3.20, `python-dotenv` 1.2.4,
  `certifi` 2026.10.23, `ruff` 0.17.2, `httpx2` 2.16.0, `markupsafe`
  3.0.4 in the docs and fuzz requirement sets, and the `types-jsonschema`
  and `types-setuptools` stubs.
- GitHub Actions bumped (#192): `setup-python` 7.1.0, `codeql-action`
  4.39.1, `docker/login-action` 4.7.0 and `gh-action-pypi-publish`
  1.14.3, each pinned by SHA.

### Security

- `msgpack>=1.2.3` (GHSA-j586-36cw-2gc2, CVE-2026-114613, high) in the
  dev group and in `requirements/build.in` and `audit.in`, where it
  arrives through cachecontrol: the C extension leaks a rejected map
  value and can drop a stale reference. The advisory was published after
  the 0.0.24 release PR merged; Dependabot #198 and #199 are folded in,
  with the requirement files recompiled in place so only msgpack moves.
- `filelock>=4.2.1` (GHSA-9vhv-jxww-xfm5, GHSA-567q-5qvw-pf92,
  GHSA-v4x8-3wr5-3wq8) in the dev group and in `requirements/build.in`
  and `audit.in`, and `virtualenv>=21.14.13` (GHSA-cx6f-vjhg-g3cc) in
  `requirements/build.in` (#191). pip-audit found both; no Dependabot
  alert covered them. With the 3.11 floor the dev-group floors now apply
  on every supported Python.

## [0.0.23] - 2026-10-20

Released with the whole camt053 suite at 0.0.23, core first. The suite
skips 0.0.21 and 0.0.22 because `camt053-mcp` had already published
0.0.22 on its own; every member now ships 0.0.23 together.

### Security

- Every open Dependabot alert is constrained so no affected version can
  resolve: `anyio>=4.14.2` as a runtime dependency (GHSA-82r6-8w77-94w6,
  critical, plus GHSA-3w57-8xmc-8v26 and GHSA-5p39-cfhj-2xmp); and in the
  dev and tool sets `urllib3>=2.8.0` (GHSA-vxq7-64xx-v4gw,
  GHSA-gh4c-6fx4-qh6g), `soupsieve>=2.9` (GHSA-gjv8-xp57-g29c,
  GHSA-j934-xhv5-fg8f), `pip>=26.2` (GHSA-qwm4-qh6w-59xr) and
  `dulwich>=1.2.9` (five advisories).
- `virtualenv>=21.7.13` in `requirements/build.in`, for four advisories
  pip-audit found that no Dependabot alert covered (PYSEC-2026-4011 to
  -4014).
- The dependency audit job now fails on a finding instead of reporting
  it, and also audits every hash-pinned `requirements/*.txt`.
- The declared runtime ranges admit no release with a published
  advisory, which the lock alone does not prove for anyone installing
  camt053: `cryptography>=50.0.0` (GHSA-g6cj-pr64-35w5,
  GHSA-jwv3-5hgf-82ww, GHSA-m2h6-j472-rp4c), `fastapi>=0.109.1`
  (PYSEC-2024-38), `lxml>=6.1.0` for the `fast` extra
  (GHSA-vfmq-68hx-4jfw), and new floors for packages the web stack
  pulls in: `starlette>=1.3.1` (GHSA-82w8-qh3p-5jfq and two more),
  `pydantic>=2.4.0`, `h11>=0.16.0`, `idna>=3.15`, `python-dotenv>=1.2.2`,
  `pyyaml>=5.4` and `certifi>=2026.10.19` (GHSA-6q48-6c7w-9gw2). `tests/test_advisory_floors.py`
  holds each floor, and every runtime range except `certifi` now has an
  upper bound.

### Changed

- Dependencies refreshed (Dependabot #165, #166, #167, #170, #171, #172,
  #180, #181, #182, #185): `fastapi` 0.156.1, `click` 8.5.0,
  `cryptography` 50.0.2, `uvicorn` 0.54.0, `lxml` 6.1.3, `black`
  26.10.1, `ruff` 0.17.1, `isort` 9.0.2, `mypy` 2.4.0, `poetry` 2.5.1,
  `starlette` 1.9.0 (1.7.0 on Python 3.10); `httpx2` joins the dev
  group so the API tests' TestClient stops warning.
  `fastapi` 0.142 and later depend on `opentelemetry-api`, so the
  OpenTelemetry API is now installed with camt053's runtime dependencies
  and telemetry is active wherever an SDK is configured.
- GitHub Actions bumped (#186) and the ClusterFuzzLite base image moved
  to the current digest (#183).
- **Suite Consistency** uses the shared script every member carries. It
  now also fails when the tree carries a version that was never
  published, needs no third-party install, and its workflow has
  SHA-pinned actions and no issue-write permission. It had failed every
  run since 2026-08-21 without opening its drift issue, because the
  `chore` label it applied does not exist.
- A **Complexity ceilings** CI job holds every function to cyclomatic 10,
  cognitive 15, Halstead difficulty 30 and 60 lines (500 per file)
  against `complexity-baseline.json`, which can only shrink
  (`make complexity`).
- `scripts/verify_versions.py` checks every version source (pyproject,
  `__version__`, `constants.VERSION`, the CHANGELOG, `CITATION.cff`, the
  README's latest-release line, `SECURITY.md`) in CI and in `make check`.
- GitHub releases are created titled `camt053 <version>` rather than the
  bare tag.
- README follows the family template, with the badge row, a rendered
  demo (`make demo`), and `DEVELOPMENT.md`, `AGENTS.md`, `CITATION.cff`,
  `docs/ARCHITECTURE.md`, `docs/POLICIES.md`, `docs/BENCHMARKS.md` and
  `docs/COMPARISON.md` added. The PR template follows the family's PR
  format.

### Fixed

- The docs build and the ClusterFuzzLite build installed `xmlschema`
  3.4.5 although the package requires `>=4.3.2` since 0.0.17; both
  requirement sets now follow `pyproject.toml`, and
  `tests/test_requirements_drift.py` fails if a pinned runtime
  dependency leaves the declared range again.
- `camt053.telemetry` type-checks and stays fully covered whether or not
  the OpenTelemetry API is installed.
- The Sphinx manual reported version 0.0.5; it now reads the version from
  `pyproject.toml`.
- `CONTRIBUTING.md`, `GOVERNANCE.md` and the README said the project is
  Apache-2.0 only; it is Apache-2.0 OR MIT. `SECURITY.md` listed 0.0.15
  as the supported release.

## [0.0.20] - 2026-08-29

Aligns the `camt053` suite on one version number.

### Changed

- Version aligned to `0.0.20` across all six packages — `camt053`,
  `camt053-lsp`, `camt053-mcp`, `camt053-loader-mt940`,
  `camt053-loader-mt942` and `camt053-writer-xlsx` — which had drifted
  to `0.0.18`, `0.0.18`, `0.0.19`, `0.0.18`, `0.0.16` and `0.0.16`. The
  suite ships one number by policy; the existing `Suite Consistency`
  workflow exists to catch exactly this and had been reporting it.
- Refreshed the vendored `tests/test_suite_conformance.py` to the
  current canonical copy, picking up the invariants added since this
  repository last took it.

## [0.0.18] - 2026-08-28

Brings this repository onto the **suite conformance gate**, and adds the
benchmark that was missing from every repository in the suite.

### Added

- **`benches/bench_statement_pipeline.py`** — three measurements, each
  chosen because it can regress without any test noticing.

  **`parse_statement` across sizes.** A statement is the one input whose
  size the caller does not control, so what matters is not speed but shape.
  Currently linear: `us/entry` moves only **1.22x** between 50 and 10,000
  entries, across a 200x size increase.

  **`list_entries` streaming against buffered.** Both are offered and the
  trade-off was never written down. At 10,000 entries streaming holds peak
  memory to **22.9 MiB against 32.9 MiB** — roughly 30% less — for about
  10% more wall-clock. If streaming's `us/entry` ever exceeds buffered at
  the largest size, the generator is materialising something it should be
  yielding.

  **`validate_statement` cold against warm.** The XSD compiles once per
  process, so the first call costs **~19x** the second — 170 ms against
  8.8 ms. That is invisible to any benchmark reporting a mean, and it
  decides a deployment question: a service validating one document per
  invocation pays it every time, a long-lived one pays it once. Measured
  in a fresh interpreter, because timing it in-process reports the warm
  number and hides the point.

  Nothing asserts a timing threshold — wall-clock is not comparable
  between machines, and a flaky performance gate teaches people to ignore
  red. CI runs `--quick`, so a benchmark that stops compiling fails the
  build rather than rotting into a file that reads as verified.

- **`tests/test_suite_conformance.py`** — invariants shared by every
  repository in the suite, vendored from one canonical copy and
  checksummed by its own test. Editing the local copy fails by design.

### Changed

- CI lints, formats and runs `benches/` alongside everything else.
- `tests/test_suite_conformance.py` is excluded from black: it is
  generated, and the suite uses three different line lengths.

## [0.0.17] - 2026-08-28

Move to xmlschema 4 so the suite can be installed as one set again.

### Changed

- `xmlschema` is now `>=4.3.2,<5.0.0`. It was `>=3.4.0,<4.0.0`, and
  `pain001` moved to 4.x at 0.0.61, which made the two mutually
  exclusive: `iso20022-mcp[all]` could not resolve at all, and that is
  the extra the documentation tells people to install. The gateway had to
  cap `pain001-mcp` below 0.0.61 to stay installable.
- No source changes were needed. This package uses `XMLSchema` and
  `XMLSchemaException`, both unchanged across the major, and the full
  suite passes on 4.3.2 at 100% coverage.

## [0.0.16] - 2026-08-21

A suite-hygiene and performance release. No change to parsing, statement
handling or reversal generation.

### Added

- **`camt053.suite` states the versioning policy.** The suite is six
  packages and nothing recorded how their versions relate. Every member
  now ships the core's version, advancing in `0.0.1` steps along the
  `0.0.x` line. Members carry a `role` (core / wrapper / loader /
  writer) for documentation; it deliberately carries no versioning
  meaning, because the rule has no exceptions.

- **`scripts/check_suite_consistency.py`** reads PyPI and fails when a
  member is behind the core, when a declared floor was never published,
  or when a member is missing. A daily workflow runs it and keeps one
  issue open rather than opening a new one each morning.

  It was needed. Every satellite sat at `0.0.14` against a `0.0.15`
  core, two of them with an unreleased `0.0.15` on `main`, and all five
  declared `camt053>=0.0.6` — nine releases stale, because a floor that
  still resolves never complains.

- **`scripts/preflight_release.py`** runs the release workflow's checks
  before the tag exists, rather than after it is public.

- **A `lockfile` CI job** in this repo and both wrappers. The wrappers
  install from hash-pinned requirements in CI but use poetry in
  `release.yml`, so a stale lock was undetectable until a tag had
  already been cut.

### Performance

- **XSD validation via libxml2 when `lxml` is installed** — 2.03ms to
  0.07ms (**31x**) on a gold-master statement.

  `lxml` is optional and auto-detected (`pip install camt053[fast]`);
  without it the pure-Python validator runs exactly as before. It can
  only shortcut an *accept*: a rejection falls through to `xmlschema`,
  which has the final say, so installing or removing `lxml` cannot turn
  a rejected document into an accepted one. Verdicts were compared
  across 28 documents — four gold-master statements plus 24 mutations —
  with no disagreement. The lxml parser is hardened by hand, since
  `defusedxml` does not cover lxml.

### Changed

- **Satellite `camt053` floors move to `>=0.0.16`**, from `>=0.0.6`.

## [0.0.15] - 2026-08-15

### Changed

- **`cryptography` ceiling raised to `<51.0.0`** (was `<50.0.0`). The old
  cap was the binding constraint on every downstream package in the
  suite: `camt053-lsp`, `camt053-mcp`, `pacs008`, `pain001-mcp`,
  `reconcile-mcp`, `structured-address-fix-mcp`, the `iso20022-*`
  servers and others could not resolve `cryptography` 50.0.0 while this
  package pinned below it. 31 open advisories across 14 repositories
  were waiting on this one line.
- `sphinx-autodoc-typehints` widened to `>=1,<4`.
- `twine` widened to `>=6.2.0,<8`.
- Dependency and workflow updates consolidated from the Dependabot
  queue (#141, #142, #143, #144), covering the python-dependencies and
  github-actions groups, `types-setuptools`, and the ClusterFuzzLite
  base image.

## [0.0.14] - 2026-07-16

### Fixed

- **Stress-worker exception handling narrowed** to `Exception` rather
  than the base class, clearing CodeQL's `py/catch-base-exception`
  (#123).
- **`click` and `markupsafe` relaxed to ranges** so that
  `iso20022-mcp[all]` resolves. Exact pins in a library force every
  consumer onto the same version, which is how the suite deadlocked
  (#124).

### Documentation

- Announcement post for the v0.0.14 lockstep release (#125).
- Supported-versions table in the security policy reconciled to v0.0.14.

## [0.0.13] - 2026-07-16

### Added

- **Load/stress suite** — new `tests/test_stress.py` behind a dedicated
  `stress` marker (wired like `perf`: outside the coverage gate, run in
  the CI `performance` job). Covers sustained 32-way concurrent parsing,
  a 4 000-entry large-document parse + reversal with a memory-bounded
  streaming check, and a parse/serialize soak loop guarding against
  memory growth.
- **Examples & docs** — Section F complete: 100% examples coverage,
  STYLEGUIDE, quickstart and deployment cookbook (#62).

### Changed

- **Version** — suite-wide lockstep bump to `0.0.13` (0.0.10–0.0.12 were
  skipped) to keep all `camt053` packages (`camt053`, `camt053-lsp`,
  `camt053-mcp`, `camt053-writer-xlsx`, `camt053-loader-mt940`) on the
  same version.
- **Dependencies** — `rich` relaxed to `>=13.7.1,<16` so the core
  library co-installs with the MCP suite; open dependabot bumps folded
  in.

### Fixed

- **Security** — resolved open CodeQL alerts (log injection, empty
  excepts) and closed the log-sanitizer passthrough for sequences and
  objects.
- **CI** — Windows-safe examples harness, clean Sphinx `-W` build, and
  the benchmark baseline rebased onto the ubuntu-latest runner.

## [0.0.9] - 2026-06-27

### Changed

- **Version** — suite-wide lockstep bump to `0.0.9`. No functional changes.

## [0.0.8] - 2026-06-26

### Changed

- **Version** — suite-wide lockstep bump to `0.0.8`. No functional changes.

## [0.0.7] - 2026-06-26

### Changed

- **Version** — suite-wide lockstep bump to `0.0.7` to keep all `camt053`
  packages (`camt053`, `camt053-lsp`, `camt053-mcp`, `camt053-writer-xlsx`,
  `camt053-loader-mt940`) on the same version. No functional changes to the
  core library in this release.

## [0.0.6] - 2026-06-22

### Added

- **Schema-version negotiation** (#58 B1). New
  `camt053.schema_version` module ships `detect_schema_version(xml)`,
  `classify_schema_version(version)`, and
  `validate_schema_version(xml, *, strict=False)` plus the constants
  `CURRENT_SCHEMA_VERSIONS` (CBPR+ producer-current `.001.08` for the
  052 / 053 / 054 family, plus the T2S R2026.NOV target `.001.13`,
  plus `camt.053.001.14`) and `DEPRECATED_SCHEMA_VERSIONS` (the
  `.02`-`.07` range still consumed by ERPs). Four stable
  classification codes via `SchemaClassification`: `current`,
  `deprecated`, `unknown` (in-family, unclassified minor), and
  `unsupported` (non-camt.05x namespace). `strict=True` mode raises
  `UnsupportedSchemaError` for the unknown / unsupported buckets;
  deprecated payloads are still accepted (real-world ERPs depend on
  them). All re-exported via `camt053.services`.

  *Per-version profile dispatch* (separate parser per minor revision)
  is a v0.0.7 deliverable; the v0.0.6 surface ships the classification
  + opt-in refusal that the wider suite (CLI / REST / MCP / LSP) will
  reach for to gate consumer-side acceptance.

- **Optional OpenTelemetry tracing + RED metrics** (#58 B7). New
  `camt053.telemetry` module ships `trace_span`, `record_request`,
  `record_error`, `record_duration`, `measure`, and the constants
  `SPAN_PARSE` / `SPAN_VALIDATE` / `SPAN_REVERSE` /
  `METRIC_REQUESTS` / `METRIC_ERRORS` / `METRIC_DURATION`. OTel is
  an **optional dependency** (`pip install camt053[telemetry]` /
  Poetry extra `telemetry`); when absent, every helper is a
  zero-overhead no-op so call sites work unconditionally. The
  services facade wraps `parse_statement`, `validate_statement`,
  and `generate_reversal` in `telemetry.measure(...)`, emitting one
  span + one request counter + one duration histogram observation
  per call, plus an error counter labelled by exception class on
  failure paths. The `safe_span_attribute` helper applies the same
  PII redaction rules (`redact_iban` / `redact_bic` / `redact_name`)
  as the structured-logging module for span attributes that touch
  account fields.

- **Append-only HMAC-SHA-256 hash-chain audit log** (#58 B6). New
  `camt053.audit` module ships `HashChain`, `AuditEvent`,
  `ChainVerification`, `compute_event_hmac`, `verify_chain`, and the
  `GENESIS_HASH` constant. Each appended event records the HMAC of
  the previous event as its `prev_hash` and a fresh HMAC over the
  canonical JSON of `(prev_hash, sequence, timestamp_utc,
  event_type, payload)` under a caller-supplied secret. Tampering
  (modified field, modified hmac, deleted event, wrong secret) is
  detected by `verify_chain` and surfaced with a stable
  diagnostic code (`HMAC_MISMATCH`, `PREV_HASH_MISMATCH`,
  `SEQUENCE_GAP`, `GENESIS_PREV_HASH`). Continuation segments are
  supported via the `starting_prev_hash` parameter. No new runtime
  deps; pure stdlib. Re-exported via `camt053.services`.

- **Hypothesis property tests for the v0.0.6 idempotency helpers**
  (#58 B8). Six new property tests pin the determinism contracts of
  `stable_reversal_reference` (same input → same output, length always
  bounded by the ISO 20022 `Max35Text` limit, custom `max_length`
  respected, `RVSL-` prefix preserved on both the readable and digest
  paths) and `compute_dedupe_key` (same XML → same key, different
  components → distinct keys). Complements the existing example-based
  tests and locks the contracts in against future refactors.

- **`services.parse_statement_lenient(xml)` — partial-batch parsing mode**
  (#58 B4). Mirrors the strict :func:`parse_statement` for the document
  envelope (root, container, group header) but catches per-entry parse
  exceptions instead of aborting. Returns a `ParseReport` envelope:
  `{"document", "corrupt_entry_count", "diagnostics"}` where each
  diagnostic carries `(stmt_index, entry_index, code, message)` so
  downstream batch jobs can process the surviving entries and surface
  the skipped ones rather than abandoning a 10,000-entry overnight file
  because one `<Ntry>` is malformed. Document-level failures (empty
  XML, malformed XML, unrecognised container) still raise
  `StatementParseError` — they are not recoverable mid-stream. New
  helpers: `camt053.parse.statement_parser.parse_document_lenient` and
  the `camt053.parse.report.ParseReport` / `EntryDiagnostic`
  dataclasses.

- **`services.compute_dedupe_key(xml)` and `compute_dedupe_keys(xml)` helpers**
  for exactly-once statement processing (#58 B3). Returns the canonical
  `"{MsgId}:{StmtId}:{ElctrncSeqNb}"` dedupe key per ISO 20022 conventions
  so downstream consumers can detect bank replays (same key → already
  processed). Multi-statement documents expose one key per statement via
  `compute_dedupe_keys`. Colon separator (invalid in ISO 20022 ID fields)
  guarantees the key can be split unambiguously back into its three
  components. New module: `camt053.parse.dedupe`. Constant
  `DEDUPE_KEY_SEPARATOR` re-exported via `camt053.services`.
- **`services.stable_reversal_reference(original)` helper** (#58 B2)
  exposes the deterministic algorithm that the reversal builder already
  uses internally. Default scheme is a human-readable `RVSL-{original}`
  prefix (preserved across releases for navigability in audit logs);
  falls back to a `RVSL-{sha256(original|REV)}` truncated digest when
  the prefixed form would exceed the ISO 20022 35-char ID limit, ensuring
  collision-resistant IDs even for long or adversarial inputs. Pinned by
  property tests; the prefix and salt are load-bearing.

- **`camt053 check-cbpr-readiness -i statement.xml` CLI command**.
  Wraps `services.check_cbpr_readiness`, prints a Rich summary table
  (or `--format json` for the full structured report), and exits 0 if
  the document is CBPR+ ready or 1 if any error-severity issue is
  raised. Warnings (deprecated schema versions) do not affect the
  exit code. Reads stdin with `-i -`.
- **`POST /check/cbpr-readiness` REST endpoint**. Wraps the same
  underlying function and returns the structured report as JSON. HTTP
  status is `200` for any parseable input (CBPR+-not-ready is a
  *result*, not an error); `400` for malformed XML; the existing
  `XmlSecurityError` handler returns `400` for hostile payloads.
  Tagged `compliance` in the OpenAPI spec.
- **`services.check_cbpr_readiness` re-export**. The function and
  `CBPR_CUTOVER_DATE` constant are now available at the
  `camt053.services` facade alongside the other public surfaces so
  the CLI, REST, MCP, and LSP consumers all import from one place.

- **`check_cbpr_readiness(xml)` pre-flight checker** for the coordinated
  CBPR+ / Fedwire / CHAPS / T2 cutover on **14-16 November 2026**.
  Walks a camt.053 payload and reports issues that will fail the
  Nov 2026 acceptance rules: schema-version drift (.02-.07 deprecated;
  .08 / .13 current) and **unstructured-only postal addresses**
  (`AdrLine` without `TwnNm` + `Ctry` siblings, the Nov 2026 reject
  case). Returns a structured report with `cbpr_ready: bool`, per-issue
  XPath-style paths, severities, stable codes, and an
  address-classification summary (fully structured / hybrid /
  unstructured-only). Available via `camt053.compliance.check_cbpr_readiness`
  and the `CBPR_CUTOVER_DATE = "2026-11-16"` constant. Backed by
  `defusedxml` and the existing `xml_guard` byte-cap + DOCTYPE
  pre-flight; raises `XmlSecurityError` / `ValueError` on hostile or
  malformed input. Part of the v0.0.6 batch tracked in #58.

## [0.0.5] - 2026-06-19

### Added

- Property-based (Hypothesis) tests for parser robustness and reversal
  invariants (#25): a new `tests/test_property_based.py` generates plausible
  and edge-case inputs and asserts that a reversing entry flips `CdtDbtInd`,
  sets the reversal indicator, and preserves amount/currency; that the parser
  never crashes on structurally-odd-but-well-formed XML and only ever raises
  `StatementParseError`; that `reverse_credit_debit` is an involution; and that
  serialise→parse round-trips preserve entries (the slower round-trip property
  is marked `slow`).
- Mutation testing with mutmut (#26): `[tool.mutmut]` configuration targeting
  `camt053/`, a documented "Mutation testing" workflow in `CONTRIBUTING.md`,
  and an advisory, non-blocking `mutation` CI job (`continue-on-error`). Not a
  required 100% gate.
- Performance benchmark suite and CI regression guard (#11): a new
  `tests/test_benchmarks.py` (marker `perf`) benchmarks parse + reversal
  generation on a representative statement with pytest-benchmark, a committed
  baseline under `.benchmarks/baseline/`, and a `performance` CI job that
  compares against it and fails only on a large (>200% mean) regression.
  Benchmarks are excluded from the 100% coverage gate (`-m "not perf"` by
  default).
- Optional structured JSON logging with PII redaction (#28). A new
  `camt053.logging` module emits one structured JSON record per log line
  (`timestamp`, `level`, `event`, and structured `context`) and redacts
  sensitive banking fields (IBAN keeps only its last four characters, BIC keeps
  its institution prefix, party/owner names keep only an initial, and amounts
  are masked) before any record reaches a handler. Logging is **off by
  default** so importing `camt053` neither configures handlers nor changes the
  root logger; callers opt in programmatically via
  `services.configure_logging()` / `camt053.logging.configure_logging()` or via
  the `CAMT053_LOG_FORMAT` (`json` / `text`) and `CAMT053_LOG_LEVEL`
  environment variables read by `configure_logging_from_env()`. Meaningful log
  points are wired through parsing (`statement.parsed` /
  `statement.parse.failed`) and reversal generation (`reversal.generated`).
  Redaction helpers (`redact_iban`, `redact_bic`, `redact_name`,
  `redact_context`) are public.
- Defense-in-depth hardening of the REST API against untrusted/malicious XML
  (#29). The FastAPI app enforces a configurable maximum request-body size
  (`CAMT053_MAX_BODY_BYTES`, default 1 MiB) via middleware, rejecting oversized
  payloads with a structured HTTP `413` — checking both the declared
  `Content-Length` and the measured streamed body so an understated length
  cannot smuggle an oversized payload through. A new
  `camt053.security.xml_guard` module (exposed as `services.guard_xml()`) runs
  a parser-agnostic pre-flight check that rejects any inline `DOCTYPE` /
  `ENTITY` declaration (neutralising XXE and "billion laughs" entity-expansion
  bombs) and enforces a byte-size limit before the payload reaches the parser,
  complementing the existing `defusedxml` parsing. Malformed or malicious input
  now returns structured 4xx error objects rather than 5xx responses or stack
  traces. Security-marked tests prove oversized payloads → 413, malformed XML →
  4xx, and XXE/entity payloads are rejected cleanly.
- Output camt.053 version selection for generated reversing entries (#8). The
  reversal services now accept a `version` argument selecting the bundled
  camt.053 schema version to emit, validated against the matching official ISO
  XSD. The default is unchanged (`camt.053.001.14`); `camt.053.001.08` is now
  also bundled (template + official XSD) so the selection is real. An unknown
  version raises a clear `ReversalGenerationError`. Surfaced via
  `services.generate_reversal(..., version=...)` / `services.generate(...)` and
  the CLI `camt053 reverse --out-version`.
- Optional pacs.004 PaymentReturn output as an alternative reversal format
  (#7). The same reversing-entry records can now be emitted as a pacs.004
  PaymentReturn document (the canonical ISO "payment return" message) carrying
  and echoing the return reason, validated against a bundled pacs.004.001.11
  XSD. Selected via `services.generate_reversal(..., output_format="pacs004")`
  and the CLI `camt053 reverse --output-format pacs004`. camt.053 remains the
  default.
- Batch processing of multiple statements or a directory (#13). A new
  `services.generate_batch(paths)` processes a list of files, a glob pattern, or
  a directory (scanned recursively for `*.xml`) in one call, producing per-file
  results with an aggregate summary and per-file error isolation (one bad file
  does not abort the batch). Exposed on the CLI as
  `camt053 reverse --batch DIR -o OUTDIR`, writing a per-file reversal to the
  output directory and reporting a succeeded/failed summary.
- Streaming, memory-bounded statement parsing (#10): a new
  `camt053.parse.statement_parser.iter_statement_entries(xml)` generator walks a
  statement with `defusedxml`'s `iterparse`, yielding each `Entry` as its
  `<Ntry>` element closes and clearing the consumed subtree so peak memory stays
  bounded by a single entry rather than the whole document. Exposed via the
  service facade as `services.iter_entries(xml)` and
  `services.list_entries(xml, streaming=True)`; for well-formed input the
  streamed entries are identical to the whole-tree `list_entries(xml)`, in
  document order. XXE / billion-laughs protection is preserved (DTDs and
  external/general entities are still rejected). The parser module docstring
  documents the streaming vs. whole-tree memory trade-offs.
- Hosted documentation site (#5): a `.github/workflows/docs.yml` GitHub Actions
  workflow builds the Sphinx documentation (API reference + Design History
  File) with `sphinx-build` and deploys it to GitHub Pages via
  `actions/configure-pages`, `actions/upload-pages-artifact`, and
  `actions/deploy-pages`. Pull requests build the docs (warnings-as-errors) for
  validation without deploying; pushes to `main` deploy. A new `docs/api.rst`
  page documents the public `camt053` / `camt053.services` / `camt053.exceptions`
  API via autodoc.
- Dependency vulnerability audit and coverage reporting in CI (#15): a new
  advisory `audit` job runs `pip-audit` against the resolved Poetry environment
  on every push/PR, and the `test` job now uploads the generated `coverage.xml`
  as a build artifact. The audit is advisory (`continue-on-error`) because the
  only outstanding findings are CVEs in the runner's own `pip` build tool, not
  in any project runtime dependency (the project's dependencies audit clean).
- GHCR Docker image publishing for the REST API (#31): a new
  `.github/workflows/docker.yml` builds the existing `Dockerfile` and pushes
  `ghcr.io/sebastienrousseau/camt053` tagged with the release version and
  `latest` on `release: published` (and `workflow_dispatch`), independent of the
  PyPI publish job and never running on PRs. A PR-safe `docker-build`
  validation job in CI builds the image (no push) to catch Dockerfile breakage.
- CycloneDX SBOM attached to releases (#32): a separate `sbom` job in the
  release workflow generates a CycloneDX SBOM with `cyclonedx-bom` and uploads
  it as a release asset via `gh release upload`. It is isolated from the PyPI
  `publish` job so an SBOM failure cannot block the package release.
- OpenSSF Scorecard workflow and README badge (#33): a new
  `.github/workflows/scorecard.yml` runs `ossf/scorecard-action` on a schedule,
  on push to `main`, and on `branch_protection_rule` (not on pull requests, so
  its code-scanning findings cannot block merges), publishing results and a
  Scorecard badge now shown in the README.

### Changed

- Cache compiled XSDs and the Jinja2 environment for faster repeated parsing,
  validation, and generation (#27): a new `camt053.xml.template_env` module
  memoises one autoescaping Jinja2 `Environment` per template directory and one
  compiled template per `(directory, name)` pair, so repeated `generate` /
  `serialize` calls reuse the compiled template instead of rebuilding it. The
  compiled XSD schema cache (`functools.lru_cache`) is now also exercised by the
  statement serialiser. Public APIs are unchanged and the cached artefacts are
  read-only, so no state leaks between documents.

### Fixed

- Broken `camt053.com` documentation links and badges (#4): the unresolved
  `https://camt053.com` website/documentation links and the "Docs" badge in
  `README.md` now point at the hosted GitHub Pages site
  (`https://sebastienrousseau.github.io/camt053/`), and the project `homepage`
  in `pyproject.toml` is repointed to the same URL.

## [0.0.4] - 2026-06-19

### Changed

- Version-alignment release with no functional code changes. This bump keeps the
  `camt053`, `camt053-mcp`, and `camt053-lsp` packages in lockstep at a single
  shared version. The companion packages shipped governance and security
  additions in their `0.0.4` releases; core's code is unchanged and is versioned
  to `0.0.4` solely to maintain a consistent version across the suite.

## [0.0.3] - 2026-06-19

### Fixed

- The version reported by `camt053.__version__`, `camt053 --version`, and the
  REST API now matches the package version. It was previously stuck at `0.0.1`
  because the in-code version strings were not bumped alongside
  `pyproject.toml`. Added a pyproject↔code version-consistency test to prevent
  this drift recurring.

## [0.0.2] - 2026-06-18

### Added

- Re-serialise a parsed statement back to camt.053 XML (round-trip): a new
  `camt053.xml.serialize_statement` module renders a parsed `ParsedDocument` /
  `Statement` back to a validated `camt.053.001.14` document via a Jinja2
  statement template, exposed as `services.serialize_statement(xml)` and
  `camt053.serialize_document` / `camt053.serialize_statement`. The output is
  deterministic and round-trip stable:
  `parse_document(serialize_statement(parse_document(xml)))` preserves the
  account, balances, and entries (references, amounts, currencies,
  credit/debit indicators, and return reasons); schema-mandatory elements
  absent from the source are filled with safe defaults so the document still
  validates against the bundled XSD (#18)
- SWIFT charset cleansing of name / narrative fields (`Nm` / `AddtlInf` /
  party / counterparty names) bound for SWIFT FIN / CBPR+ rails: a new
  `camt053.compliance` module transliterates or strips characters outside the
  SWIFT X charset (`é` → `e`, `ß` → `ss`, smart quotes / dashes folded) and
  enforces field maximum lengths, returning a `FieldCleansing` audit report of
  what changed. Wired into the reversal path as opt-in
  (`services.generate_reversal(xml, cleanse=True)` /
  `services.generate(records, cleanse=True)`, default off so existing golden
  output is unchanged) and exposed directly via
  `services.cleanse_records(records) -> {"changed", "fields"}`. Cleansed
  reversals still validate against the bundled XSD (#19)
- Resilient parsing of malformed-but-recoverable statements: missing optional
  elements degrade gracefully (read as `None` / empty), unknown / extra
  elements and unexpected namespaces and prefixes are ignored rather than
  fatal, while genuinely non-well-formed XML still raises a
  `StatementParseError` carrying precise source context (1-based `line`, plus
  column where the parser reports one). Recovery limits are documented in the
  parser module docstring and covered by a dedicated resilience test suite
  (#16)
- Configurable reason-code action policy mapping ISO return reason codes to a
  handling action (`return` / `retry` / `ignore`) with a sensible built-in
  default (account-level rejections such as AC01/AC04/AC06/AC13 return,
  transient conditions such as AM04/AM05 retry, informational reasons ignore;
  unknown / unmapped codes fall back to a configurable default). Exposed via
  `services.classify_reason(code) -> {"code", "name", "action"}` and
  `services.reason_policy() -> {"default", "actions", "policy"}` (both accept
  an `overrides` mapping and a custom `default`); surfaced on the CLI as an
  Action column on `camt053 reasons` and a new `camt053 classify -r AC04`
  command (#24)
- Add a `--format {table,json}` option to the `camt053 entries` and
  `camt053 reverse` commands (`table` is the default). For `entries`, `json`
  emits the (optionally filtered) entries as a JSON array; for `reverse`,
  `json` emits a `{"message_type", "reason_code", "xml"}` envelope instead
  of raw XML. The `parse` command accepts `--format json` as a no-op alias
  for symmetry. Exit codes are unchanged (#9)
- Ship a PEP 561 `py.typed` marker so downstream projects pick up the
  library's inline type hints (#3)
- `services.validate_statement(xml)` and a `camt053 validate` CLI command
  that validate an incoming camt.052 / camt.053 / camt.054 document against
  the matching official ISO 20022 XSD (detected from its namespace),
  returning a `{"valid", "message_type", "errors"}` report (#17)
- Filter statement entries by `status`, booking-date range (`date_from` /
  `date_to`), and amount range (`min_amount` / `max_amount`) — all ANDed
  with the existing reason filter — via `services.filter_entries(...)` and
  new `--status` / `--from` / `--to` / `--min` / `--max` flags on the
  `camt053 entries` command (#21)
- Export parsed (and optionally filtered) entries to CSV or JSON via the
  `camt053 entries --export {csv,json}` option, to stdout or a file
  (`-o/--output`); CSV ships a stable, documented column set and an empty
  statement yields a header-only CSV / `[]` JSON (#23)
- Expose amounts as `Decimal` via `Entry.amount_decimal` and
  `Balance.amount_decimal` (the string `amount` is kept verbatim for XML
  fidelity; empty/invalid values yield `None`), and add an ISO 4217 currency
  validator (`camt053.validation.currency_validator` with
  `validate_currency(code)` and `currency_minor_units(code)`) plus
  `services.validate_currency(code) -> {"code", "valid", "minor_units"}`
  (EUR=2, JPY=0, BHD=3, …) (#22)
- Expand the ISO 20022 `ExternalReturnReason1Code` table to cover the
  common SEPA / CBPR+ return reasons (AC01–AC14, AG01/AG02, AM01–AM09,
  BE01/BE05, CNOR/DNOR, DT01, ED01/ED05, FF01, MD01/MD06/MD07, MS02/MS03,
  NARR/NOAS/NOOR, RC01, RR01–RR04, SL01, TM01) with their official names,
  and add `services.validate_reason_code(code) -> {"code", "name", "valid"}`
  (case-insensitive; unknown codes report `valid=False`); the full set is
  listed by `camt053 reasons` (#12)
- Give every exception in `camt053.exceptions` a stable, unique class-level
  `code` (e.g. `STATEMENT_PARSE_ERROR`, `REVERSAL_GENERATION_ERROR`) so
  consumers can switch on `exc.code` without depending on class names or
  message text; documented as a code → meaning table in the module
  docstring and the README (#30)
- Add a security policy (`SECURITY.md`) describing supported versions and the
  coordinated-disclosure process, a Dependabot configuration keeping the `pip`
  and `github-actions` ecosystems up to date weekly, and a weekly CodeQL code
  scanning workflow for Python (#14)
- Add GitHub issue templates (bug report and feature request, the latter
  prompting for an `As a / I want / So that` user story and `Given/When/Then`
  acceptance criteria), a pull-request template, and a `CODEOWNERS` file;
  expand `CONTRIBUTING.md` with the protected-branch requirements, the 100%
  coverage gate, the ruff / black / mypy toolchain, and signed-commit
  guidance (#34)

### Fixed

- Reverse matching entries across **all** statements in a document, not
  just the first; a return reason carried only by a later statement is no
  longer missed (#20)

## [0.0.1] - 2026-06-17

### Added

- Initial release of the camt053 library for ISO 20022 camt
  Bank-to-Customer Cash Management messages (2025/2026 maintenance
  release, variant `.001.14`)
- Namespace-agnostic statement parser for camt.053 (Bank to Customer
  Statement), camt.052 (Account Report), and camt.054 (Debit Credit
  Notification), into a typed model (group header, statements, accounts,
  balances, entries, and transaction details)
- Return-reason extraction and filtering, including the headline AC04
  (Closed Account) case, with a table of common ISO external return
  reason codes
- Reversing-entry generation: a one-shot workflow that reads an incoming
  statement, selects the entries carrying a given return reason, and emits
  a validated camt.053.001.14 reversal statement (credit/debit indicator
  flipped, `RvslInd` set, return reason carried in `RtrInf`)
- Generated reversals are validated against the **official ISO 20022
  camt.053.001.14 XSD** bundled with the package
- Shared service facade (`camt053.services`) backing the CLI, REST API,
  MCP server, and LSP server, so every interface behaves identically
- Click + Rich CLI (`camt053`) with `parse`, `entries`, `reverse`,
  `message-types`, `reasons`, and `validate-id` commands
- FastAPI REST API with parse, entries, reverse, validation, and
  reference endpoints
- IBAN, BIC, and LEI validators (ISO 13616 / ISO 9362 / ISO 17442)
- JSON Schema validation for the flat reversing-entry record vocabulary
- Path-traversal protection and XXE-safe XML parsing (`defusedxml`)
- Companion package `camt053-mcp`: a Model Context Protocol server
  exposing camt053 as agent tools (Python 3.10+)
- Companion package `camt053-lsp`: a Language Server for authoring
  reversing-entry data with diagnostics, completion, and hover
  (Python 3.10+)

[0.0.23]: https://github.com/sebastienrousseau/camt053/releases/tag/v0.0.23
[0.0.20]: https://github.com/sebastienrousseau/camt053/releases/tag/v0.0.20
[0.0.18]: https://github.com/sebastienrousseau/camt053/releases/tag/v0.0.18
[0.0.17]: https://github.com/sebastienrousseau/camt053/releases/tag/v0.0.17
[0.0.16]: https://github.com/sebastienrousseau/camt053/releases/tag/v0.0.16
[0.0.15]: https://github.com/sebastienrousseau/camt053/releases/tag/v0.0.15
[0.0.14]: https://github.com/sebastienrousseau/camt053/releases/tag/v0.0.14
[0.0.13]: https://github.com/sebastienrousseau/camt053/releases/tag/v0.0.13
[0.0.9]: https://github.com/sebastienrousseau/camt053/releases/tag/v0.0.9
[0.0.8]: https://github.com/sebastienrousseau/camt053/releases/tag/v0.0.8
[0.0.7]: https://github.com/sebastienrousseau/camt053/releases/tag/v0.0.7
[0.0.6]: https://github.com/sebastienrousseau/camt053/releases/tag/v0.0.6
[0.0.5]: https://github.com/sebastienrousseau/camt053/releases/tag/v0.0.5
[0.0.4]: https://github.com/sebastienrousseau/camt053/releases/tag/v0.0.4
[0.0.3]: https://github.com/sebastienrousseau/camt053/releases/tag/v0.0.3
[0.0.2]: https://github.com/sebastienrousseau/camt053/releases/tag/v0.0.2
[0.0.1]: https://github.com/sebastienrousseau/camt053/releases/tag/v0.0.1
