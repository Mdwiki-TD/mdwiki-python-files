# Check list to make sure all the jobs are working

## To be moved to mdw.toolforge.org

- [ ] python3 c9/pwb.py python_entries/wikidata_sync/sync_p11143.py all add addq
- [ ] python3 c9/pwb.py python_entries/wikidata_sync/add_unlinked_tags.py
- [ ] python3 c9/pwb.py python_entries/reports/missing_rtt_category.py
- [ ] python3 c9/pwb.py python_entries/reports/new_pages_import_history.py

## All

- [ ] python3 c9/pwb.py python_entries/db_maintenance/check_translated_targets.py
- [ ] python3 c9/pwb.py python_entries/db_maintenance/purge_stale_entries.py
- [ ] python3 c9/pwb.py python_entries/db_maintenance/resolve_db_redirects.py
- [ ] python3 c9/pwb.py python_entries/qids/build_qid_tables.py all add
- [ ] python3 c9/pwb.py python_entries/qids/find_missing_qids.py redirects add
- [ ] python3 c9/pwb.py python_entries/qids/resolve_merged_qids.py fix all
- [ ] python3 c9/pwb.py python_entries/translations/link_published_user_pages.py
