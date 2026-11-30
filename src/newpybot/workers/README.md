```
pybot/workers/
├── db_maintenance/                  # Maintenance of local database tables
│   ├── resolve_db_redirects.py      # ← db_work/get_red.py
│   ├── check_translated_targets.py  # ← db_work/check_titles.py
│   └── purge_stale_entries.py       # ← db_work/days_7.py
│
├── translations/                    # Track published translations in Wikipedia
│   └── link_published_user_pages.py # ← fix_user_pages/bot.py
│
├── qids/                            # Maintenance of local QIDs tables
│   ├── build_qid_tables.py          # ← td_other_qids/make_list.py
│   ├── find_missing_qids.py         # ← mdpages/find_qids.py
│   └── resolve_merged_qids.py       # ← td_other_qids/fix_qids.py
│
├── wikidata_sync/                   # Sync MDWiki with Wikidata
│   ├── p11143/
│   │   └── sync_p11143.py           # ← mdw/p11143_bot/bot.py
│   └── unlinked_wikibase/
│       └── add_unlinked_tags.py     # ← mdw/unlinked_wb/bot.py
│
└── reports/                         # Reports published on MDWiki
    ├── missing_rtt_category.py      # ← updates/listo.py
    └── new_pages_import_history.py  # ← updates/io.py
```
