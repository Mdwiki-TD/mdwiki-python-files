# All Scripts in [`mdwiki-jobs.yaml`](../../toolforge/mdwiki-jobs.yaml):

## db_maintenance

### resolve_db_redirects.py

Resolves redirects in the local QID databases (`qids` and `qids_others`). It checks whether page titles stored in the database have become redirects on `MDWiki.org`, then either updates the title to the redirect target or removes duplicate entries where both the old and new titles already exist.

```bash
$HOME/www/python/venv/bin/python3 c9/pwb.py python_entries/db_maintenance/resolve_db_redirects.py
```

### purge_stale_entries.py

Cleans up stale database entries older than 7 days. It deletes rows from the `pages` table (where no target has been set) and the `in_process` table (where processing started more than a week ago), keeping the working tables free of orphaned or abandoned records.

```bash
$HOME/www/python/venv/bin/python3 c9/pwb.py python_entries/db_maintenance/purge_stale_entries.py
```

## translations

### link_published_user_pages.py

Reviews articles published in user subpages and checks whether they have been moved to the main (article) namespace on Wikipedia. When a page is found in mainspace, it links it to its Wikidata item (QID) and updates the translation tracking database with the new target and author information.

```bash
$HOME/www/python/venv/bin/python3 c9/pwb.py python_entries/translations/link_published_user_pages.py
```

### check_translated_targets.py

Validates translated article targets across all Wikipedia language editions. For each `target` in the `pages` table, it checks whether the target page still exists, has been deleted, or has become a redirect. It updates the database with new redirect targets and marks deleted pages, then posts a summary report to [`User:Mr. Ibrahem/tofix`](https://mdwiki.org/wiki/User:Mr._Ibrahem/tofix) on MDWiki.

```bash
$HOME/www/python/venv/bin/python3 c9/pwb.py python_entries/db_maintenance/check_translated_targets.py
```

## qids

### build_qid_tables.py

Rebuilds and updates the local QID tracking lists (`qids` and `qids_others` tables). It compares the full set of MDWiki pages against what is already stored, looks up QIDs from Wikidata for any missing entries, adds new title–QID pairs to the database, and tags newly discovered pages with the unlinked wikibase tag on MDWiki.

```bash
$HOME/www/python/venv/bin/python3 c9/pwb.py python_entries/qids/build_qid_tables.py all add
```

### find_missing_qids.py

Looks up Wikidata QIDs for articles in the local `qids` table that currently have no QID assigned. It queries the English Wikipedia API in batches of 100 to resolve page titles to their Wikidata items, optionally creates new Wikidata items for pages without one, and stores the results back in the database.

```bash
$HOME/www/python/venv/bin/python3 c9/pwb.py python_entries/qids/find_missing_qids.py redirects add
```

### resolve_merged_qids.py

Detects and resolves Wikidata QID redirects/merges in the local database. It queries Wikidata for redirect chains among stored QIDs, updates the database to replace old QIDs with their current targets, fixes the `{{#unlinkedwikibase}}` tags on affected MDWiki pages, and adds any missing pages from MDWiki into the QID tracking tables.

```bash
$HOME/www/python/venv/bin/python3 c9/pwb.py python_entries/qids/resolve_merged_qids.py fix all
```

## Wikidata sync

### sync_p11143.py

Synchronises the Wikidata property [P11143](https://www.wikidata.org/wiki/Property:P11143) (MDWiki article ID) between the local QID databases and Wikidata. It detects new items that need the property added, fixes existing values, and identifies duplicate QIDs sharing the same P11143 value.

```bash
$HOME/www/python/venv/bin/python3 c9/pwb.py python_entries/wikidata_sync/sync_p11143.py all add addq
```

### add_unlinked_tags.py

Adds the `{{#unlinkedwikibase:id=Q...}}` parser function tag to MDWiki pages that have a Wikidata QID in the database but are missing the tag in their wikitext. This links unconnected MDWiki pages to their corresponding Wikidata items so they appear as interlanguage links.

```bash
$HOME/www/python/venv/bin/python3 c9/pwb.py python_entries/wikidata_sync/add_unlinked_tags.py
```

## mdwiki.org Reports

### missing_rtt_category.py

Compares the articles listed on `WikiProjectMed:List` against `Category:RTT` to identify pages that are missing the RTT (Ready to Translate) category. It publishes the results — split into articles and redirects — to [`User:Mr. Ibrahem/List`](https://mdwiki.org/wiki/User:Mr._Ibrahem/List) on MDWiki.

```bash
$HOME/www/python/venv/bin/python3 c9/pwb.py python_entries/reports/missing_rtt_category.py
```

### new_pages_import_history.py

Retrieves the creation timestamp of every MDWiki page via the API and splits them into two groups: pages created before and after July 2020. It then updates [`User:Mr. Ibrahem/pages`](https://mdwiki.org/wiki/User:Mr._Ibrahem/pages) on MDWiki with a sortable table listing newer pages and providing import-history links for each.

```bash
$HOME/www/python/venv/bin/python3 c9/pwb.py python_entries/reports/new_pages_import_history.py
```
