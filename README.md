# BioMCP

A Biorouter extension for BioMCP.

Read-only search across public biomedical sources through
[BioMCP](https://github.com/genomoncology/biomcp) 0.9.3: genes, variants,
clinical trials, articles, drugs, diseases, pathways and proteins, with typed
lookups that pivot from one to another (PubMed, Europe PMC, PubTator, ClinVar,
MyVariant, MyGene, ClinicalTrials.gov, OncoKB, openFDA, Reactome, cBioPortal
and more).

Current version: **0.1.2**

It is packaged as a `.brxt` bundle. Install it from BAAM in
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

- **Literature Search** is the bibliographic search (OpenAlex, Crossref, PubMed, Semantic
  Scholar, bioRxiv, Unpaywall). Use BioMCP for entity-centred questions (this gene,
  this variant, trials for this condition) and Literature Search for search over the
  literature itself.
- **Public Bio Databases** looks up identifiers and sequences (NCBI E-utilities and
  BLAST, UniProt, Ensembl, ClinPGx). BioMCP replaces Clinical Variant for ClinVar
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

## Provenance and credits

Runs BioMCP 0.9.3 by Ian Maurer (MIT); extension by the Baranzini Lab.

The program below does the work; the Baranzini Lab wrote the extension around it.

### Sources

| Source | Version or commit | Licence | Credit and people | Use and what |
| --- | --- | --- | --- | --- |
| [BioMCP](https://github.com/genomoncology/biomcp) | version 0.9.3 | MIT | Ian Maurer; people: Justin Yeakley, Anibee Zingalis | installed as a dependency and launched at run time: biomcp-cli wheel installed from PyPI, pinned by SHA-256, and launched by the extension; not bundled |

Changes for Biorouter: Packaging only: the lab wrote the extension (launcher, policy and packaging) around the program.

### Data and services

| Data or service | Kind | Provider | Terms | How it is used | Citation |
| --- | --- | --- | --- | --- | --- |
| [PubMed](https://pubmed.ncbi.nlm.nih.gov) | service | National Center for Biotechnology Information, US National Library of Medicine | NLM public-domain search and metadata service; terms: https://www.ncbi.nlm.nih.gov/books/NBK25501/ (as BioMCP 0.9.3's source inventory records it, reviewed 2026-04-10) | read at run time |  |
| [Europe PMC](https://europepmc.org) | service | EMBL-EBI (Europe PMC) | open literature metadata service; article and full-text licenses vary by record; terms: https://europepmc.org/RestfulWebService (as BioMCP 0.9.3's source inventory records it, reviewed 2026-09-27) | read at run time |  |
| [PubTator](https://www.ncbi.nlm.nih.gov/research/pubtator3) | service | National Center for Biotechnology Information, US National Library of Medicine | NCBI/NLM public-domain annotation service; terms: https://www.ncbi.nlm.nih.gov/research/pubtator3/api (as BioMCP 0.9.3's source inventory records it, reviewed 2026-10-16) | read at run time |  |
| [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar) | service | National Center for Biotechnology Information, US National Library of Medicine | NCBI public-domain submission archive; terms: https://www.ncbi.nlm.nih.gov/clinvar/docs/maintenance_use/ (as BioMCP 0.9.3's source inventory records it, reviewed 2026-09-27) | read at run time |  |
| [MyVariant.info](https://myvariant.info) | service | Scripps Research (Su and Wu labs) | BioThings aggregation service; indirect providers retain their own terms; terms: https://docs.myvariant.info/en/latest/ (as BioMCP 0.9.3's source inventory records it, reviewed 2026-09-27) | read at run time |  |
| [MyGene.info](https://mygene.info) | service | Scripps Research (Su and Wu labs) | BioThings aggregation service; source-specific terms remain attached to underlying records; terms: https://docs.mygene.info/en/latest/ (as BioMCP 0.9.3's source inventory records it, reviewed 2026-09-27) | read at run time |  |
| [ClinicalTrials.gov](https://clinicaltrials.gov) | service | US National Library of Medicine | U.S. government public information service; terms: https://clinicaltrials.gov/data-api/about-api (as BioMCP 0.9.3's source inventory records it, reviewed 2026-09-27) | read at run time |  |
| [OncoKB](https://www.oncokb.org) | service | Memorial Sloan Kettering Cancer Center | custom provider terms; academic research access is no-fee but licensed, commercial/clinical use requires a paid license; terms: https://faq.oncokb.org/licensing (as BioMCP 0.9.3's source inventory records it, reviewed 2026-09-27) | read at run time |  |
| [OpenFDA](https://open.fda.gov) | service | US Food and Drug Administration | FDA-origin public data and API terms; terms: https://open.fda.gov/apis/authentication/ (as BioMCP 0.9.3's source inventory records it, reviewed 2026-04-18) | read at run time |  |
| [Reactome](https://reactome.org) | service | Reactome | Reactome pathway content is CC BY 4.0, with some data exports additionally placed under CC0; terms: https://reactome.org/license (as BioMCP 0.9.3's source inventory records it, reviewed 2026-09-27) | read at run time |  |
| [cBioPortal](https://www.cbioportal.org) | service | cBioPortal for Cancer Genomics | public API with study-specific downstream terms; terms: https://www.cbioportal.org/ (as BioMCP 0.9.3's source inventory records it, reviewed 2026-09-27) | read at run time |  |
| [Semantic Scholar API](https://www.semanticscholar.org/product/api) | service | Allen Institute for AI | custom API license agreement between the user and The Allen Institute for Artificial Intelligence (AI2) (Semantic Scholar API License Agreement, https://www.semanticscholar.org/product/api/license, last updated 2023-05-17, read 2026-11-29), which restricts repackaging, resale and broad commercial redistribution (as BioMCP 0.9.3's source inventory records it, reviewed 2026-09-27); reached on a shared rate limit without a key, or with S2_API_KEY | read at run time |  |
| [NCI Clinical Trials Search API](https://clinicaltrialsapi.cancer.gov/) | service | National Cancer Institute | custom provider API terms; downstream reuse follows NCI's API terms; terms: https://clinicaltrialsapi.cancer.gov/ (as BioMCP 0.9.3's source inventory records it, reviewed 2026-09-27); used only when NCI_API_KEY is set | read at run time, for trial searches that name source nci |  |
| [DisGeNET](https://www.disgenet.com/) | service | DisGeNET | restricted: commercial use requires a commercial license, and standard licenses prohibit redistribution and resale of all or part of the database; terms: https://support.disgenet.com/support/solutions/articles/202000087487-do-i-need-a-commercial-license-can-i-use-disgenet-data-in-my-product- (as BioMCP 0.9.3's source inventory records it, reviewed 2026-10-18); used only when DISGENET_API_KEY is set | read at run time |  |
| [AlphaGenome API](https://deepmind.google/science/alphagenome/) | service | Google DeepMind | restricted: the hosted API permits non-commercial use under the provider's terms, and its FAQ disallows clinical decision-making; terms: https://google-deepmind-alphagenome.readthedocs-hosted.com/faqs.html#what-terms-of-use-apply-to-alphagenome-outputs (as BioMCP 0.9.3's source inventory records it, reviewed 2026-10-18); used only when ALPHAGENOME_API_KEY is set | read at run time |  |
| [KEGG](https://www.kegg.jp) | service | KEGG | custom KEGG terms: academic users may use the website freely, non-academic use requires a commercial license, and query access grants no redistribution license; terms: https://www.kegg.jp/kegg/legal.html (as BioMCP 0.9.3's source inventory records it, reviewed 2026-09-27) | read at run time; BIOMCP_DISABLE_SOURCES=kegg leaves it out |  |
| [The other sources BioMCP 0.9.3 queries](https://github.com/genomoncology/biomcp/blob/v0.9.3/docs/reference/source-licensing.md) | service | each source's own operator | each source's own terms, which BioMCP's source licensing page lists with their addresses, 77 sources in all, among them ClinGen, GWAS Catalog, gnomAD, ChEMBL, UniProt, STRING and Open Targets, and fields derived from COSMIC and DrugBank; some restrict commercial or clinical use, and BIOMCP_DISABLE_SOURCES turns sources off | read at run time by BioMCP |  |

### References

| Reference | Credit | Citation or note |
| --- | --- | --- |
| [BioMCP](https://github.com/genomoncology/biomcp) | Ian Maurer, Justin Yeakley and Anibee Zingalis | Ian Maurer, Justin Yeakley and Anibee Zingalis. BioMCP, version 0.9.3 (released 2026-10-17). https://github.com/genomoncology/biomcp; BioMCP's CITATION.cff asks those who use it in research to cite the software |

### Contributors

- Wanjun Gu, Baranzini Lab, UCSF: author

The copyright lines and licences of the components above are in `NOTICE`.

Curated and organized by Wanjun Gu, Baranzini Lab, UCSF.

## License

The launcher is Apache-2.0. BioMCP is MIT; see `NOTICE`.
