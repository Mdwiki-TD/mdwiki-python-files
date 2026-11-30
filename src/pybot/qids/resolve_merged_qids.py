"""
Detects and resolves Wikidata QID redirects/merges in the local database.
Queries Wikidata for redirect chains among stored QIDs, updates the
database to replace old QIDs with their current targets, fixes the
{{#unlinkedwikibase}} tags on affected MDWiki pages, and adds any missing
pages from MDWiki into the QID tracking tables.

python3 c9/pwb.py td_core/td_other_qids/resolve_merged_qids all
python3 c9/pwb.py td_core/td_other_qids/resolve_merged_qids -others
python3 c9/pwb.py td_core/td_other_qids/resolve_merged_qids td
python3 c9/pwb.py td_core/td_other_qids/resolve_merged_qids redirects

USED IN mdwiki-jobs.yaml
"""

import logging
import sys

from wikidata_sync.unlinked_wikibase.add_unlinked_tags import work_un

from src.pybot.pybot_helpers.db.mdapi_sql.services import sql_qids, sql_qids_others
from src.pybot.pybot_helpers.md_core_helps.apis import cat_cach, wikidataapi
from src.pybot.pybot_helpers.md_core_helps.bots.check_title import valid_title

logger = logging.getLogger(__name__)

all_pages = cat_cach.from_cache()
all_pages = [x for x in all_pages[:] if valid_title(x)]


def replace_in_sql(reds, ty) -> None:

    table_name = "qids_others" if ty == "other" else "qids"

    for numb, (old_q, new_q) in enumerate(reds.items(), start=1):
        logger.info(f"{numb}, old_q: {old_q}, new_q: {new_q}")

        qua = f'update {table_name} set qid = "{new_q}" where qid = "{old_q}"'

        if "fix" in sys.argv:
            # python3 c9/pwb.py md_core/mdpy/cashwd redirects fix
            if table_name == "qids_others":
                sql_qids_others.set_qid_where_qid(new_q, old_q)
            else:
                sql_qids.set_qid_where_qid(new_q, old_q)
        else:
            logger.info(qua)
            logger.info('add "fix" to sys.argv to fix them..')


def get_redirects(to_work):

    logger.info("start ()")

    new_list = list(to_work.keys())

    logger.info(f"start (), {len(new_list)=}")

    reds = wikidataapi.get_redirects(new_list)

    return reds


def add_to_qids(sql_results_qids, ty) -> None:

    logger.info(f"start ({ty=})")

    all_in = list(sql_results_qids)

    new_list = {title: "" for title in all_pages if title not in all_in}

    logger.info(f"len of new_list: {len(new_list)}")

    if not new_list:
        logger.info("new_list empty.. exit()..")
        return

    sql_qids.add_titles_to_qids(new_list, add_empty_qid=True)


def do(ty) -> None:

    if ty == "other":
        sql_results_qids = sql_qids_others.get_others_qids()
    else:
        sql_results_qids = sql_qids.get_all_qids()

    to_work = {q: t for t, q in sql_results_qids.items() if q != ""}

    p_reds = get_redirects(to_work)

    reds = {o_q: n_q for o_q, n_q in p_reds.items() if n_q != o_q}

    logger.info(f"len of redirects: {len(p_reds)}, len of reds after remove the sames: {len(reds)}")

    if reds:
        logger.info(f'{len(reds)=} add "fix" to sys.argv to fix them..')
        replace_in_sql(reds, ty)

    tab = {to_work.get(old_q): new_q for old_q, new_q in reds.items() if to_work.get(old_q)}

    work_un(tab)

    logger.info("_______________")

    add_to_qids(sql_results_qids, ty)


def start() -> None:

    tys = ["td"]

    if "all" in sys.argv:
        tys = ["td", "other"]

    if "-others" in sys.argv:
        tys = ["other"]

    for ty in tys:
        do(ty)
