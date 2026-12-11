# Theory sources

This repository owns theory manuscripts and the working record of their digestion into claims. Lean declarations, proofs, Blueprint and frozen membership are maintained in [trureturing](https://github.com/the-omega-institute/trureturing).

| Path | Contents |
| --- | --- |
| `docs/develop/theory/` | Current manuscripts |
| `docs/develop/archive/theory/` | Retired manuscripts |
| `Meta/Digestion/atoms/sha256/` | Original content-addressed atom bytes |
| `Meta/Digestion/backfill/` | Source metadata, context pointers, outstanding claims, coverage and settlement |
| `Library/` | Source-byte snapshots for registered literature inputs, taken from the main repository |
| `src/TheoryDigestion/` | Intake, queries and ledger writers |

[Read theory manuscripts and literature notes together](https://the-omega-institute.github.io/trureturing-source-theories/). The reader follows references across both repositories.

## Reproducing mathematical experiments

The manuscript reader links to the preserved author programs and runnable examples for [CFMP](https://github.com/the-omega-institute/trureturing-experiments/blob/8f34ab6e21dd646bbc2cebb801c094ae96a6fdf4/experiments/cfmp-fibonacci/author/README.md), [finite-field RT](https://github.com/the-omega-institute/trureturing-experiments/blob/8f34ab6e21dd646bbc2cebb801c094ae96a6fdf4/experiments/figure-eight-f9/author/README.md), [rectangular-grid transport](https://github.com/the-omega-institute/trureturing-experiments/blob/8f34ab6e21dd646bbc2cebb801c094ae96a6fdf4/experiments/grid-parity-transport/README.md), [Erdős 272](https://github.com/the-omega-institute/trureturing-experiments/blob/e018a7fc8ff2c74d26b37b616991fe7a4c2e7257/experiments/erdos272/author/README.md), [Erdős 699](https://github.com/the-omega-institute/trureturing-experiments/blob/e018a7fc8ff2c74d26b37b616991fe7a4c2e7257/experiments/erdos699-lucas/author/README.md), and [Kneser embeddings](https://github.com/the-omega-institute/trureturing-experiments/blob/e018a7fc8ff2c74d26b37b616991fe7a4c2e7257/experiments/kneser-embeddings/author/README.md). The reproduction commands use the listed directory in the experiments repository.

## Riemann hypothesis

Trureturing includes the compact form of Levent Alpöge’s proof in D5. Use `import D5.S3.Zeros.GRH` for Mathlib’s `RiemannHypothesis` and the theorems on nonvanishing and critical-strip zeros of Dirichlet L-functions. The Golden Observer survey records a separate research route with its own claims. [D5 entry](https://github.com/the-omega-institute/trureturing/blob/a19094368d5f93838c5f275a589d5846b7818580/D5/S3/Zeros/GRH.lean) · [Frozen declarations](https://github.com/the-omega-institute/trureturing/blob/a19094368d5f93838c5f275a589d5846b7818580/Golden/Frozen/state/D5/S3/Zeros/GRH.lean.json)

The Golden Observer survey describes the literature through its August 30, 2026 cutoff. The Lean and Mathlib communities subsequently verified Levent Alpöge’s proof of Mathlib’s classical Riemann hypothesis. The current primary Lean repository is leanprover-community/riemann-hypothesis, whose main branch contains the community-maintained cleanup and five-theorem entry point. The historical replay archive is the-omega-institute/riemann-hypothesis. [Golden Observer survey](docs/develop/theory/GOLDEN_OBSERVER_RH_ROUTE.md) · [Lean and Mathlib statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) · [Current primary repository](https://github.com/leanprover-community/riemann-hypothesis)

## Working with a source

Install Git and the .NET 10 SDK. Run the commands in this checkout. A prose contribution can consist of the manuscript alone. To start or update its ledger, use its path on first ingestion and its source ID for queries.

```sh
make ingest SOURCE=docs/develop/theory/ACTUAL_MINIMUM_CUT_KERNEL.md
make search-atoms SOURCE=actual-minimum-cut-kernel LIMIT=5
make atom-context SOURCE=actual-minimum-cut-kernel ATOM_ID=05a3789a520a4d00402bc44d5a95ab3005d247603214c68affd604c8ac91fa7c
```

`show-atom` reads one atom. `decompose` accepts `ATOM_ID`, optional `SPLIT_AT` byte offsets and `DRY_RUN=1`. `settle`, `settle-batch` and `settle-clear` take `REQUEST`, `REQUESTS` and `ATOM_ID` respectively. Use `source-dispatch SOURCES=… DEFAULT=excluded` to opt out of automatic selection. `retire-sources SOURCES=… MODE=archive` previews retirement of a terminal source. Repeat with `WRITE=1` to apply it. Inspect the Git diff and commit the writer's output with the corresponding source change.

## Reproduce the Erdős 699 prime-gap certificate

With mise installed, run `make erdos699-prime-gap` in this checkout. The command writes the JSON certificate for the interval through 2^31 and includes the first prime above that endpoint when measuring gaps. To select a shorter interval, pass `PRIME_GAP_ENDPOINT=1000`. [Source volume, sections 26–28](docs/develop/theory/ERDOS_699_BINOMIAL_COMMON_PRIME.md)

## Check a settlement batch

Run `make settle-context-check REQUESTS=rows.toml` to preview the same ordered `[[requests]]` input as `make settle-batch`. The preview evaluates each row against the preceding successful rows in memory. It reports every unusable row with its record number, verifies neighbor IDs and the selected occurrence, and exits nonzero when any row fails. Apply the batch with `make settle-batch REQUESTS=rows.toml`.

For an older JSON plan containing a `settle` array of objects with `atom_id`, use `make settle-context-check PLAN=plan.json`. This checks that each atom has a single resolvable occurrence. A repeated occurrence needs an explicit `occurrence_index` in the TOML request. Set `ALLOW_MISSING=1` with a JSON plan to skip absent atom blobs.

For parallel work, use the [atom selection commands](scripts/README-selection.md) to filter eligible claims, exclude ongoing work, compare against D5 declarations, and rank number-theory candidates.

## Cover with a frozen declaration

`make cover` resolves the main trureturing repository’s `dev` branch and reads the requested module’s frozen state at that commit. The selector must identify one declaration in the module. A batch resolves the branch once and shares each module’s state across its rows. The source editor checks that the declaration’s hypotheses and conclusion cover the claim.

```sh
make cover ATOM_ID="$atom" GID="$gid"
make cover-batch ATOMS=rows.tsv
```

Run `make cover-gid-check ATOMS=rows.tsv` to check the declaration selectors before applying a batch. It uses the same TSV and branch or export settings as `cover-batch`, reports each distinct GID once, and exits nonzero if a selector fails. This read-only check also works in a sparse checkout without the atom ledger.

Set `TRUTH_BRANCH` to follow a different main-repository branch. Each branch receipt records the branch, the observed commit, the module statement ID, the SHA-256 of the frozen state and the declaration name key. The declaration-level statement ID is available from a verified truth export. Repeating a cover while the module’s frozen state is identical preserves the existing receipt across unrelated branch updates.

For offline use or a release-specific declaration ID, supply all three export arguments. Use a trusted version 2 truth export and its published digest. The transport filename can end in `v1.json`.

Both inputs support declaration measurements from the strict Omega backend when present. An empty strict axiom array records a measurement. Cover continues to resolve the canonical declaration identity and record its provenance.

```sh
make cover ATOM_ID="$atom" GID="$gid" TRUTH_EXPORT="$export_file" \
  SOURCE_COMMIT="$main_commit" EXPORT_SHA256="$export_digest"
```

## Source history

The initial import preserves the original Git subtrees, paths, source bytes, atom IDs and existing receipts. Pre-import commit IDs refer to the original repository. For a historical context migration, set `THEORY_LEGACY_REPOSITORY` to an existing checkout containing the requested main-repository commit. The snapshot used for the initial import is [93279cc105e](https://github.com/the-omega-institute/trureturing/tree/93279cc105e94c6a96e05298c9986beb6bf37603). The [import commit](https://github.com/the-omega-institute/trureturing-source-theories/commit/2a39da5107abbfa3a72cc883486dbc15a15994a1) records the source revision.

The `theory-required` check runs the capacity check on changed manuscripts and runs digestion tests when the runtime, scripts, tests or their workflow change.
