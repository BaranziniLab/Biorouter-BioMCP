# BioMCP for Biorouter

Read-only search across public biomedical sources through
[BioMCP](https://github.com/genomoncology/biomcp) 0.9.3: genes, variants,
clinical trials, articles, drugs, diseases, pathways and proteins, with typed
lookups that pivot from one to another (PubMed, Europe PMC, PubTator, ClinVar,
MyVariant, MyGene, ClinicalTrials.gov, OncoKB, openFDA, Reactome, cBioPortal
and more).

Current version: **0.1.0**

This is a Biorouter extension (a `.brxt` bundle). Install it from BAAM in
Biorouter, or from a file:

```bash
biorouter extension install dist/biomcpagent.brxt
```

## Data terms

BioMCP retrieves data from upstream sources, and **each source's own terms govern
how you may use what it returns**. Some restrict commercial or clinical use (KEGG
distinguishes academic from other use, for example). Check the
[per-source terms](https://github.com/genomoncology/biomcp/blob/v0.9.3/docs/reference/source-licensing.md)
before you rely on the data. To leave out sources, set `BIOMCP_DISABLE_SOURCES`, for
example `kegg` or the group `commercial-restricted`.

## What it runs

BioMCP ships as the `biomcp-cli` wheel on PyPI: one native binary for macOS (Apple
silicon and Intel), Linux (x86_64 and arm64, glibc 2.28 or later) and Windows
(x86_64). `uv.lock` pins version 0.9.3 with a SHA-256 for every platform's wheel.
The launcher finds that binary in the extension's own environment and starts
`biomcp mcp`.

Before it starts BioMCP, the launcher removes every `BIOMCP_*` variable that would
point BioMCP at another host (`*_BASE`, `*_URL`, `*_ORIGIN` and test fixtures), so a
key you set is only ever sent to the service it belongs to.

## Tools

BioMCP's MCP mode offers seven tools, all marked read only, so Biorouter's Smart
approval runs them without asking:

- `search` and `get`: typed, bounded search and lookup for genes, variants, trials,
  articles, drugs, diseases, pathways, proteins, pharmacogenes, GWAS hits and more.
- `variant_articles`: a bounded batch of literature for a variant.
- `variant_normalize_car`, `variant_erepo`, `gene_cspec`: ClinGen Allele Registry
  normalization, ClinGen expert curation assertions and ClinGen criteria
  specifications.
- `biomcp`: one read-only BioMCP command, for what the typed tools cannot express.
  BioMCP refuses mutations, binary downloads and self-update here.

## Settings

All are optional. Each key is secret and goes only to its own service.

| Variable | Secret | Purpose |
| --- | --- | --- |
| `NCBI_API_KEY` | yes | ClinVar, PubMed, PubTator and PMC, with higher rate limits |
| `S2_API_KEY` | yes | Semantic Scholar citation helpers |
| `OPENFDA_API_KEY` | yes | openFDA, with higher rate limits |
| `NCI_API_KEY` | yes | NCI Clinical Trials Search (`source: nci`) |
| `ONCOKB_TOKEN` | yes | OncoKB therapy and evidence levels |
| `DISGENET_API_KEY` | yes | Scored DisGeNET gene and disease associations |
| `ALPHAGENOME_API_KEY` | yes | AlphaGenome variant effect prediction |
| `BIOMCP_DISABLE_SOURCES` | no | Sources to leave out, comma separated |

BioMCP keeps an HTTP cache in your user cache folder (`~/Library/Caches/biomcp` on
macOS); `BIOMCP_CACHE_DIR` moves it.

## How it relates to other BAAM extensions

- **LiteratureAgent** is the bibliographic search (OpenAlex, Crossref, PubMed, Semantic
  Scholar, bioRxiv, Unpaywall). Use BioMCP for entity-centred questions (this gene,
  this variant, trials for this condition) and LiteratureAgent for search over the
  literature itself.
- **Public Bio Databases** looks up identifiers and sequences (NCBI E-utilities and
  BLAST, UniProt, Ensembl, ClinPGx). BioMCP replaces ClinicalVariantAgent for ClinVar
  and MyVariant.

## Development

```bash
uv sync --locked
uv run python -m unittest discover -s tests -v   # BRXT_OFFLINE=1 skips the live queries
uv run python scripts/build_brxt.py
```

To move to a newer BioMCP: change the pin in `pyproject.toml` and
`BIOMCP_VERSION` in `src/biomcpagent/launcher.py`, run `uv lock`, review the tool
list, update `tests/expected_tools.json` and `tools_count`, then bump the version
with `scripts/version.py`. The release workflow publishes a pushed `vX.Y.Z` tag that
equals the manifest version.

## License

The launcher is Apache-2.0. BioMCP is MIT; see `NOTICE`.
