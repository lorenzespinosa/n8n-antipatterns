# n8n-antipatterns

[![CI](https://github.com/lorenzespinosa/n8n-antipatterns/actions/workflows/ci.yml/badge.svg)](https://github.com/lorenzespinosa/n8n-antipatterns/actions/workflows/ci.yml)

A scheduled workflow stops running. Nobody gets a failure alert because there was no run to report. The [first error handling example](catalog/error-handling.md#err-1-no-error-workflow-set) explains why a separate check for missed runs matters.

Use this catalog when reviewing an n8n workflow. Each entry describes what you might notice, how to address it and where to check the source. Some checks can run in n8n-lint. Others need someone who knows the process.

## Quick start

Read it in the browser: start with [Error handling](catalog/error-handling.md), then walk the other categories below.

To check link formatting and local targets offline (needs git and zsh, which ships with macOS):

```sh
git clone https://github.com/lorenzespinosa/n8n-antipatterns.git
cd n8n-antipatterns
zsh scripts/check-links.zsh
```

The script checks URL formatting and whether relative links point to local files. It does not visit external sites.

## Find an entry offline

From the repository root, search by symptom or entry ID with Python 3 (no packages needed):

```sh
python3 scripts/find-pattern.py "duplicate records"
python3 scripts/find-pattern.py ERR-4 --show-fix
```

Both commands point to `ERR-4`. Add `--show-fix` to read the suggested fix in the terminal. For duplicate records, check whether a retry uses the same order ID or creates a fresh key on every attempt.

The search prints the file, line number and heading. It ignores case, treats multiple words as a phrase and skips source lists. No match exits `1`. A missing or blank query exits `2`.

## Use it as a review checklist

1. Copy the category lists below into your pull request template or
   review notes.
2. For each entry, check the workflow under review against the
   **Symptom** line.
3. Match a symptom, read the **Fix** line, and check the **Caught by
   lint** line to see whether a tool can hold the line for you.

A workflow is review-ready when every category has been walked once.

## Categories

- [Error handling](catalog/error-handling.md) (5 entries): failures that
  nobody sees, retries that duplicate work.
- [Credentials and secrets](catalog/credentials-and-secrets.md) (4
  entries): keys in the open, credentials that expire or spread.
- [Performance and memory](catalog/performance-and-memory.md) (5
  entries): loops that bloat, runs that stall, one core doing everything.
- [Workflow structure and naming](catalog/workflow-structure-and-naming.md)
  (4 entries): monolith canvases, silent renames, merge misuse.
- [Expressions](catalog/expressions.md) (4 entries): undefined values,
  legacy syntax, two clocks, wrong code mode.
- [CI and version control](catalog/ci-and-version-control.md) (4
  entries): no backups, live edits, deploy collisions, surprise upgrades.
- [Security](catalog/security.md) (4 entries): open webhooks, unsigned
  requests, default exposure, leaking execution data.

## Relation to n8n-lint

Entries carry a **Caught by lint** line. A rule id such as `SEC-01`,
`BP-04`, or `SCHEMA-03` refers to a rule in [n8n-lint](https://github.com/lorenzespinosa/n8n-lint), a static checker
for exported n8n workflow JSON. It reads the export and reports these
rules before a workflow ever runs.

Most entries say **none**. Those patterns live in context a static check
cannot see: which branch "should never" fire, whether a key derives from
business data, whether anyone reads an alert channel. Use this catalog
for those; use the linter for what it catches; keep both in the loop.

## Sources policy

- Every entry cites at least one public source that was fetched and
  returned HTTP 200 on the date recorded in [sources.md](sources.md).
- Numbers quoted in entries come from the cited community audit thread
  and are attributed there, not presented as our own measurements.
- An entry with no source is either dropped or marked
  **practitioner-observed** with no attribution. The current catalog
  contains no such entries: all 30 are sourced.
- Sources are forum threads, product documentation, the vendor blog, or
  the changelog. No private or internal material.

## Checking links offline

The repository ships an offline validator. It checks that every URL in
the markdown is well-formed (http or https, public host only), that
every relative link resolves to a file in the tree, and that every URL
cited in catalog entries appears in sources.md. It makes no network
requests.

Run it from the repository root:

    zsh scripts/check-links.zsh

Run the built-in self test, which plants bad links in a temporary tree
and expects the validator to catch them:

    zsh scripts/check-links.zsh --self-test

Both commands exit 0 on success and 1 on failure.

## Contributing

New entries need at least one verifiable public source: a forum thread,
a docs page, a changelog entry, or a vendor blog post. Verify the URL
returns 200 before sending the change, add it to sources.md with the
fetch date, and run the link checker.

## Limitations

- The catalog is a review aid, not a full audit. Thirty entries cover common, well-sourced patterns, not every way a workflow can fail.
- Numbers in entries come from the cited community sources and were not measured again here.
- n8n changes quickly. Sources were fetched on 2026-11-07; check the linked page if a setting name or menu has moved.
- The link checker is offline. It checks link shape, private hosts, relative targets, and that cited URLs appear in sources.md. It does not check that a page is still live.

## Related tools

Part of a small set of n8n tools by the same author:

- [n8n-lint](https://github.com/lorenzespinosa/n8n-lint): static checks for one workflow export, built for CI. The rule ids in "Caught by lint" lines point here.
- [n8n-audit](https://github.com/lorenzespinosa/n8n-audit): scored health report for a folder of workflows.
- [n8n-diff](https://github.com/lorenzespinosa/n8n-diff): what really changed between two workflow exports.
- [n8n-antipatterns](https://github.com/lorenzespinosa/n8n-antipatterns): this catalog.

## Support and contact

Built and maintained by Lorenz Leslie Espinosa, IT systems and automation
consultant. For a review of your workflows against this catalog, help fixing
what it finds, or ongoing support, visit
[lorenzespinosa.com](https://lorenzespinosa.com). Please leave client names
and confidential details out of a first message.

## License

[MIT](LICENSE)
