# All Scripts in [`mdwiki-jobs.yaml`](../mdwiki-jobs.yaml):

## db_work

### get_red.py

Resolves redirects in the local QID databases (`qids` and `qids_others`). It checks whether page titles stored in the database have become redirects on `MDWiki.org`, then either updates the title to the redirect target or removes duplicate entries where both the old and new titles already exist.

```bash
$HOME/www/python/venv/bin/python3 c9/pwb.py pybot/td_core/db_work/get_red.py
```

### check_titles.py

Validates translated article targets across all Wikipedia language editions. For each `target` in the `pages` table, it checks whether the target page still exists, has been deleted, or has become a redirect. It updates the database with new redirect targets and marks deleted pages, then posts a summary report to [`User:Mr. Ibrahem/tofix`](https://mdwiki.org/wiki/User:Mr._Ibrahem/tofix) on MDWiki.

```bash
$HOME/www/python/venv/bin/python3 c9/pwb.py pybot/td_core/db_work/check_titles.py
```

### days_7.py

Cleans up stale database entries older than 7 days. It deletes rows from the `pages` table (where no target has been set) and the `in_process` table (where processing started more than a week ago), keeping the working tables free of orphaned or abandoned records.

```bash
$HOME/www/python/venv/bin/python3 c9/pwb.py pybot/td_core/db_work/days_7.py
```

## fix_user_pages

### bot.py

Reviews articles published in user subpages and checks whether they have been moved to the main (article) namespace on Wikipedia. When a page is found in mainspace, it links it to its Wikidata item (QID) and updates the translation tracking database with the new target and author information.

```bash
$HOME/www/python/venv/bin/python3 c9/pwb.py pybot/fix_user_pages/bot.py
```

## updates

### io.py

Retrieves the creation timestamp of every MDWiki page via the API and splits them into two groups: pages created before and after July 2020. It then updates [`User:Mr. Ibrahem/pages`](https://mdwiki.org/wiki/User:Mr._Ibrahem/pages) on MDWiki with a sortable table listing newer pages and providing import-history links for each.

```bash
$HOME/www/python/venv/bin/python3 c9/pwb.py pybot/md_core/updates/io.py
```

### listo.py

Compares the articles listed on `WikiProjectMed:List` against `Category:RTT` to identify pages that are missing the RTT (Ready to Translate) category. It publishes the results — split into articles and redirects — to [`User:Mr. Ibrahem/List`](https://mdwiki.org/wiki/User:Mr._Ibrahem/List) on MDWiki.

```bash
$HOME/www/python/venv/bin/python3 c9/pwb.py pybot/md_core/updates/listo.py
```

## mdw

### p11143_bot/bot.py

Synchronises the Wikidata property [P11143](https://www.wikidata.org/wiki/Property:P11143) (MDWiki article ID) between the local QID databases and Wikidata. It detects new items that need the property added, fixes existing values, and identifies duplicate QIDs sharing the same P11143 value.

```bash
$HOME/www/python/venv/bin/python3 c9/pwb.py pybot/mdw/p11143_bot/bot.py all add addq
```

### unlinked_wb/bot.py

Adds the `{{#unlinkedwikibase:id=Q...}}` parser function tag to MDWiki pages that have a Wikidata QID in the database but are missing the tag in their wikitext. This links unconnected MDWiki pages to their corresponding Wikidata items so they appear as interlanguage links.

```bash
$HOME/www/python/venv/bin/python3 c9/pwb.py pybot/mdw/unlinked_wb/bot.py
```

## qids

### find_qids.py

Looks up Wikidata QIDs for articles in the local `qids` table that currently have no QID assigned. It queries the English Wikipedia API in batches of 100 to resolve page titles to their Wikidata items, optionally creates new Wikidata items for pages without one, and stores the results back in the database.

```bash
$HOME/www/python/venv/bin/python3 c9/pwb.py pybot/td_core/mdpages/find_qids.py redirects add
```

### fix_qids.py

Detects and resolves Wikidata QID redirects/merges in the local database. It queries Wikidata for redirect chains among stored QIDs, updates the database to replace old QIDs with their current targets, fixes the `{{#unlinkedwikibase}}` tags on affected MDWiki pages, and adds any missing pages from MDWiki into the QID tracking tables.

```bash
$HOME/www/python/venv/bin/python3 c9/pwb.py pybot/td_core/td_other_qids/fix_qids.py fix all
```

### make_list.py

Rebuilds and updates the local QID tracking lists (`qids` and `qids_others` tables). It compares the full set of MDWiki pages against what is already stored, looks up QIDs from Wikidata for any missing entries, adds new title–QID pairs to the database, and tags newly discovered pages with the unlinked wikibase tag on MDWiki.

```bash
$HOME/www/python/venv/bin/python3 c9/pwb.py pybot/td_core/td_other_qids/make_list.py all add
```
