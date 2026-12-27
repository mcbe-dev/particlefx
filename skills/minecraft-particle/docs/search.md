# Reference search

The public shelf and Python CLI use the approved catalog and the same [search settings](../search-config.json). The interface is English. Search accepts English or Korean aliases, and the CLI can display Korean summaries. Every visible recipe has an annotation. Use the original summary and technical fields alongside the AI-authored classification.

## Find a starting point

Run from the repository root with Python 3.10+.

```sh
python -m pip install "Pillow>=9.1" "jsonschema>=4.18"
python skills/minecraft-particle/tools/fx.py search "green healing ground area" --limit 5
python skills/minecraft-particle/tools/fx.py search "초록색 회복 장판" --lang ko --strict --json
python skills/minecraft-particle/tools/fx.py search --purpose healing --placement ground --script usable
python skills/minecraft-particle/tools/fx.py similar gale_cut --limit 5 --json
python skills/minecraft-particle/tools/fx.py inspect mcfx:healing_field --json
python skills/minecraft-particle/tools/fx.py taxonomy motion --json
python skills/minecraft-particle/tools/fx.py techniques gale_cut --json
```

The first lookup builds a local index under the tools directory's ignored Python cache. Later queries reuse it until source files change. To use a specific snapshot, build with `python web/build.py` and append `--catalog dist` to any lookup. This reads catalog.json and taxonomy.json without running recipes. Use matching v1 files from the same build. Keep the whole skill directory together.

Search and similar return ten hits by default. Use `--sort newest` for Git addition order. JSON includes parsed terms, per-result scores, matched and missing terms, and a recipe path relative to the skill folder. Inspect returns the entire reference record. Read the recipe before using an effect. Preview settings and historical observations cannot guarantee in-game results.

## Query syntax

| Query | Meaning |
| --- | --- |
| `mcfx:healing_field` | Exact Bedrock identifier |
| `"healing field"` | Require a normalized phrase in the name, keywords or description |
| `purpose:healing color:green` | Require both tags |
| `purpose:attack\|counter` | Accept either purpose |
| `shape:ring shape:cross` | Require both shapes |
| `style:trail -element:fire` | Exclude effects tagged with fire. Untagged effects can remain. |
| `technique:flipbook script:usable` | Require a flipbook and allow a cast without a script |
| `tested:partial` | Limited [in-game observations](../../../docs/bedrock-samples.md). Use `tested:bedrock` for a recorded full pass. |
| `similar:gale_cut element:ice` | Rank other effects by similarity and require the ice tag |

Other fields are motion, placement, and element. Use `taxonomy` to inspect IDs and translations. Prefix a negative-only CLI query with `--` after flags so the shell argument parser treats it as text. Named CLI flags accept the same aliases as field filters. Quote multiword labels such as `placement:"above head"`.

Unqualified words are suggestions. The engines normalize Unicode, case, underscores, spaces and hyphens, prefer longer phrases and expand known Korean particles and aliases. Unknown terms use substring matching. The engines require at least half of the nonmandatory terms and place partial hits below complete hits. Use `--strict` to hide partial hits. Structured filters always apply. Exact IDs and names receive bonuses. Similarity scores use weighted set overlap. The default balanced mode requires a shared visual or semantic attribute. Use **All similar** and **Compare by**, or run `fx.py similar gale_cut --by motion`. The search syntax `similar:gale_cut by:motion` and URL `?similar=gale_cut&by=motion` select the same mode. Appearance requires a shared shape, element or color. Motion, purpose and technique each require overlap in the selected field. Scores compare records within one query.

## Share and inspect

Open **Filters** to narrow the list. Counts reflect the other active groups, including partial hits. Within a panel, selected options are alternatives. Click the active filter again to remove it. Click **newest** again to restore relevance. The unfiltered shelf groups entries by primary style.

The address bar retains query and filter state, for example `?q=healing&placement=ground&color=green&sort=newest` or `?similar=gale_cut`. A detail link adds the effect and its preset after the hash. **Info** links to the recipe and available verification notes. Click a tag to start a fresh list. **Copy for AI** includes the source record, recipe URL, current preview link and the [technique guide](techniques.md) when one exists. Run `fx.py techniques` to list all guides, or pass the guide name or the example recipe ID. The guides live in `taxonomy.json` for offline use. When clipboard writes are unavailable, copy the selected JSON manually.

## Verify

After a public build, run `python web/search_parity.py`. It compares parsed terms, matches, scores, missing conditions and both sort orders. It checks the original 50-record sample separately and tests top-five results on the full library. The [expanded benchmark](search-cases.json) counts an expected ID only for complete results. It reports top-five hits, mean reciprocal rank truncated at five, and unresolved queries. Expectations are editorial examples and do not measure user satisfaction. The [README](../../../README.md) describes the optional browser tests.
