#!/usr/bin/env bash
# Moves/renames the pybot job scripts into the task-based layout.
# Usage: ./migrate_pybot.sh [PYBOT_DIR]   (default: ./pybot)
# Add --dry-run as the 2nd argument to only print the commands.
set -euo pipefail

BASE="${1:-pybot}"
DRY="${2:-}"
cd "$BASE"

run() {
    if [ "$DRY" = "--dry-run" ]; then echo "git mv $1 $2"; else git mv "$1" "$2"; fi
}

mv_script() {
    local src="$1" dst="$2"
    [ -f "$src" ] || { echo "SKIP (missing): $src" >&2; return; }
    mkdir -p "$(dirname "$dst")"
    run "$src" "$dst"
}

# db_maintenance
mv_script td_core/db_work/get_red.py      db_maintenance/resolve_db_redirects.py
mv_script td_core/db_work/check_titles.py db_maintenance/check_translated_targets.py
mv_script td_core/db_work/days_7.py       db_maintenance/purge_stale_entries.py

# translations
mv_script fix_user_pages/bot.py           translations/link_published_user_pages.py

# qids
mv_script td_core/td_other_qids/make_list.py  qids/build_qid_tables.py
mv_script td_core/mdpages/find_qids.py        qids/find_missing_qids.py
mv_script td_core/td_other_qids/fix_qids.py   qids/resolve_merged_qids.py

# wikidata_sync
mv_script mdw/p11143_bot/bot.py           wikidata_sync/p11143/sync_p11143.py
mv_script mdw/unlinked_wb/bot.py          wikidata_sync/unlinked_wikibase/add_unlinked_tags.py

# reports
mv_script md_core/updates/listo.py        reports/missing_rtt_category.py
mv_script md_core/updates/io.py           reports/new_pages_import_history.py

echo "Done. Review helper modules/imports left in the old folders."
