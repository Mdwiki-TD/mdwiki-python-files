```
src/
│
├── pybot/
│   │
│   ├── db/
│   │   │
│   │   ├── analytics/
│   │   │   ├── __init__.py
│   │   │   ├── client.py
│   │   │   ├── maps.py
│   │   │   └── replica_db.py
│   │   │
│   │   ├── mdapi_sql/
│   │   │   │
│   │   │   ├── services/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── sql_for_mdwiki.py
│   │   │   │   ├── sql_qids.py
│   │   │   │   └── sql_qids_others.py
│   │   │   │
│   │   │   ├── __init__.py
│   │   │   └── sql_td_bot.py
│   │   │
│   │   └── __init__.py
│   │
│   ├── fix_user_pages/
│   │   ├── __init__.py
│   │   ├── del_records.py
│   │   ├── fix_it_db.py
│   │   ├── fix_it_db_new.py
│   │   └── user_bot.py
│   │
│   ├── md_core/
│   │   │
│   │   ├── stats/
│   │   │   │
│   │   │   ├── editors/
│   │   │   │   ├── de.json
│   │   │   │   ├── es.json
│   │   │   │   ├── fr.json
│   │   │   │   ├── ja.json
│   │   │   │   ├── or.json
│   │   │   │   └── ru.json
│   │   │   │
│   │   │   ├── __init__.py
│   │   │   ├── all2.py
│   │   │   ├── ar.py
│   │   │   ├── by_site.py
│   │   │   ├── editors.py
│   │   │   ├── qids.json
│   │   │   ├── qids.py
│   │   │   └── start.sh
│   │   │
│   │   ├── updates/
│   │   │   ├── __init__.py
│   │   │   └── c2023.py
│   │   │
│   │   └── __init__.py
│   │
│   ├── md_core_helps/
│   │   │
│   │   ├── apis/
│   │   │   │
│   │   │   ├── sup/
│   │   │   │   │
│   │   │   │   ├── cookies/
│   │   │   │   │
│   │   │   │   ├── __init__.py
│   │   │   │   ├── cookies_bot.py
│   │   │   │   └── su_login.py
│   │   │   │
│   │   │   ├── wd_bots/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── wd_post_new.py
│   │   │   │   ├── wd_rest_new.py
│   │   │   │   └── wikidataapi_post.py
│   │   │   │
│   │   │   ├── __init__.py
│   │   │   ├── cat_cach.py
│   │   │   ├── mdwiki_api_call.py
│   │   │   ├── mw_views.py
│   │   │   ├── user_accounts.py
│   │   │   ├── wiki_api.py
│   │   │   └── wikidataapi.py
│   │   │
│   │   ├── bots/
│   │   │   ├── __init__.py
│   │   │   ├── check_title.py
│   │   │   ├── en_to_md.py
│   │   │   └── py_tools.py
│   │   │
│   │   ├── __init__.py
│   │   └── tw.7z
│   │
│   ├── mdwiki_api/
│   │   ├── __init__.py
│   │   ├── mdwiki_page.py
│   │   └── wiki_page.py
│   │
│   ├── newapi/
│   │   │
│   │   ├── api_client/
│   │   │   ├── __init__.py
│   │   │   ├── client.py
│   │   │   ├── cookies_client.py
│   │   │   ├── exceptions.py
│   │   │   └── requests_handler.py
│   │   │
│   │   ├── client_wiki/
│   │   │   │
│   │   │   ├── api_utils/
│   │   │   │   │
│   │   │   │   ├── bot_edit/
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── bot_edit_by_templates.py
│   │   │   │   │   ├── bot_edit_by_time.py
│   │   │   │   │   └── edit_checker.py
│   │   │   │   │
│   │   │   │   ├── __init__.py
│   │   │   │   ├── ask_bot.py
│   │   │   │   ├── handel_errors.py
│   │   │   │   ├── txtlib.py
│   │   │   │   └── user_agent.py
│   │   │   │
│   │   │   ├── categories/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── catdepth_new.py
│   │   │   │   └── category_db.py
│   │   │   │
│   │   │   ├── pages/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── data.py
│   │   │   │   └── super_page.py
│   │   │   │
│   │   │   ├── __init__.py
│   │   │   ├── all_apis.py
│   │   │   ├── bot_api.py
│   │   │   └── constants.py
│   │   │
│   │   ├── core/
│   │   │   └── exceptions.py
│   │   │
│   │   ├── utils/
│   │   │   ├── __init__.py
│   │   │   ├── functions_timer.py
│   │   │   └── README.md
│   │   │
│   │   ├── __init__.py
│   │   ├── config.py
│   │   └── page.py
│   │
│   ├── p11143_bot/
│   │   ├── __init__.py
│   │   ├── filter_helps.py
│   │   └── wd_helps.py
│   │
│   ├── td_core/
│   │   │
│   │   ├── mdcount/
│   │   │   │
│   │   │   ├── bots/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── countref_bots.py
│   │   │   │   ├── ref.py
│   │   │   │   ├── regex_scanner.py
│   │   │   │   └── wtp_refs.py
│   │   │   │
│   │   │   └── __init__.py
│   │   │
│   │   ├── mdpages/
│   │   │   ├── __init__.py
│   │   │   ├── cashwd.py
│   │   │   ├── create_qids.py
│   │   │   └── find_mt.py
│   │   │
│   │   ├── td_other_qids/
│   │   │   ├── __init__.py
│   │   │   ├── all_pages.json
│   │   │   └── qids_help.py
│   │   │
│   │   ├── __init__.py
│   │   └── td_dirs.py
│   │
│   ├── workers/
│   │   │
│   │   ├── db_maintenance/
│   │   │   ├── __init__.py
│   │   │   ├── check_translated_targets.py
│   │   │   ├── purge_stale_entries.py
│   │   │   └── resolve_db_redirects.py
│   │   │
│   │   ├── qids/
│   │   │   ├── __init__.py
│   │   │   ├── build_qid_tables.py
│   │   │   ├── find_missing_qids.py
│   │   │   └── resolve_merged_qids.py
│   │   │
│   │   ├── reports/
│   │   │   ├── __init__.py
│   │   │   ├── missing_rtt_category.py
│   │   │   └── new_pages_import_history.py
│   │   │
│   │   ├── translations/
│   │   │   ├── __init__.py
│   │   │   └── link_published_user_pages.py
│   │   │
│   │   ├── wikidata_sync/
│   │   │   │
│   │   │   ├── p11143/
│   │   │   │   ├── __init__.py
│   │   │   │   └── sync_p11143.py
│   │   │   │
│   │   │   ├── unlinked_wikibase/
│   │   │   │   ├── __init__.py
│   │   │   │   └── add_unlinked_tags.py
│   │   │   │
│   │   │   └── __init__.py
│   │   │
│   │   └── README.md
│   │
│   ├── __init__.py
│   └── check_titles_helps.py
│
├── python_entries/
│   │
│   ├── db_maintenance/
│   │   ├── __init__.py
│   │   ├── check_translated_targets.py
│   │   ├── purge_stale_entries.py
│   │   └── resolve_db_redirects.py
│   │
│   ├── qids/
│   │   ├── __init__.py
│   │   ├── build_qid_tables.py
│   │   ├── find_missing_qids.py
│   │   └── resolve_merged_qids.py
│   │
│   ├── reports/
│   │   ├── __init__.py
│   │   ├── missing_rtt_category.py
│   │   └── new_pages_import_history.py
│   │
│   ├── translations/
│   │   ├── __init__.py
│   │   └── link_published_user_pages.py
│   │
│   ├── wikidata_sync/
│   │   ├── __init__.py
│   │   ├── add_unlinked_tags.py
│   │   └── sync_p11143.py
│   │
│   ├── __init__.py
│   └── README.md
│
└── __init__.py

```