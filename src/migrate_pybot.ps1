# Moves/renames the pybot job scripts into the task-based layout (Windows / PowerShell).
#
# Usage (from the repository root):
#   powershell -ExecutionPolicy Bypass -File .\migrate_pybot.ps1
#   powershell -ExecutionPolicy Bypass -File .\migrate_pybot.ps1 -Base pybot -DryRun
#
# Requires git on PATH. Uses "git mv" so history is preserved.

param(
    [string]$Base = "pybot",
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"

if (-not (Test-Path -LiteralPath $Base -PathType Container)) {
    Write-Error "Folder not found: $Base"
    exit 1
}

# source -> destination (relative to $Base)
$moves = [ordered]@{
    # db_maintenance
    "td_core/db_work/get_red.py"          = "db_maintenance/resolve_db_redirects.py"
    "td_core/db_work/check_titles.py"     = "db_maintenance/check_translated_targets.py"
    "td_core/db_work/days_7.py"           = "db_maintenance/purge_stale_entries.py"

    # translations
    "fix_user_pages/bot.py"               = "translations/link_published_user_pages.py"

    # qids
    "td_core/td_other_qids/make_list.py"  = "qids/build_qid_tables.py"
    "td_core/mdpages/find_qids.py"        = "qids/find_missing_qids.py"
    "td_core/td_other_qids/fix_qids.py"   = "qids/resolve_merged_qids.py"

    # wikidata_sync
    "mdw/p11143_bot/bot.py"               = "wikidata_sync/p11143/sync_p11143.py"
    "mdw/unlinked_wb/bot.py"              = "wikidata_sync/unlinked_wikibase/add_unlinked_tags.py"

    # reports
    "md_core/updates/listo.py"            = "reports/missing_rtt_category.py"
    "md_core/updates/io.py"               = "reports/new_pages_import_history.py"
}

Push-Location $Base
try {
    foreach ($src in $moves.Keys) {
        $dst = $moves[$src]

        if (-not (Test-Path -LiteralPath $src -PathType Leaf)) {
            Write-Warning "SKIP (missing): $src"
            continue
        }

        if ($DryRun) {
            Write-Host "git mv $src $dst"
            continue
        }

        $dstDir = Split-Path -Parent $dst
        New-Item -ItemType Directory -Force -Path $dstDir | Out-Null

        git mv -- $src $dst
        if ($LASTEXITCODE -ne 0) {
            Write-Error "git mv failed for $src"
            exit $LASTEXITCODE
        }
    }
}
finally {
    Pop-Location
}

Write-Host "Done. Review helper modules/imports left in the old folders."
