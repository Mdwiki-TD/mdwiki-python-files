"""
Synchronises the Wikidata property P11143 (MDWiki article ID) between
the local QID databases and Wikidata. Detects new items that need the
property added, fixes existing values, and identifies duplicate QIDs
sharing the same P11143 value.

Usage:

python c9/pwb.py pybot/wikidata_sync/p11143/sync_p11143.py -others
python c9/pwb.py pybot/wikidata_sync/p11143/sync_p11143.py -td

USED IN mdwiki-jobs.yaml
"""

import logging
import sys
from typing import Any

from ...pybot_helpers.db.mdapi_sql.services import sql_qids, sql_qids_others
from ...pybot_helpers.p11143_bot.wd_helps import add_p11143_to_qids_in_wd, fix_in_wd, make_in_wd_tab

from ...pybot_helpers.db.mdapi_sql.services import sql_for_mdwiki

from ...pybot_helpers.p11143_bot.filter_helps import remove_in_db_elements

logger = logging.getLogger(__name__)


def duplicate(merge_qids) -> None:
    # ايجاد عناصر ويكي بيانات بها قيمة الخاصية في أكثر من عنصر
    va_tab = {}

    for q, va in merge_qids.items():
        if va not in va_tab:
            va_tab[va] = []

        if q not in va_tab[va]:
            va_tab[va].append(q)

    va_tab_x = {k: v for k, v in va_tab.items() if len(v) > 1}

    if va_tab_x:
        logger.info(f"len of va_tab_x: {len(va_tab_x)}")
        for va, qs in va_tab_x.items():
            logger.info(f"va:{va}, qs:{qs}")

    logger.info("() end...")


def add_q(new_qids, ty) -> None:

    logger.info(f"len of new_qids: {len(new_qids)}")

    if len(new_qids) == 0:
        return

    if len(new_qids) < 10:
        logger.info("\n".join([f"{k}:{v}" for k, v in new_qids.items()]))

    rows = sql_for_mdwiki.mdwiki_sql_dict("SELECT DISTINCT article_id FROM category_members")
    td_list = [x["article_id"] for x in rows]

    newtitles_not_td = {title: qid for qid, title in new_qids.items() if title not in td_list}
    newtitles_in_td = {title: qid for qid, title in new_qids.items() if title in td_list}

    logger.info(f": {len(newtitles_in_td)=}, {len(newtitles_not_td)=}")

    if not newtitles_in_td and not newtitles_not_td:
        return

    logger.info('add "addq" to sys.argv to add them to qids')

    if newtitles_in_td:
        logger.info("sql_qids.add_titles_to_qids(newtitles_in_td):")
        for title, qid in newtitles_in_td.items():
            logger.info(f"\t add {title} to qid {qid}")

    if newtitles_in_td:
        logger.info("sql_qids_others.add_titles_to_qids(newtitles_not_td):")

        for title, qid in newtitles_not_td.items():
            logger.info(f"\t add {title} to qid {qid}")

    logger.info('add "addq" to sys.argv to add them to qids')

    if "addq" in sys.argv:
        sql_qids.add_titles_to_qids(newtitles_in_td)

        sql_qids_others.add_titles_to_qids(newtitles_not_td)


def work_qids(ty, qids_list) -> dict[str, Any]:

    in_wd = make_in_wd_tab()

    logger.info(f"len of in_wd: {len(in_wd)}")

    if not in_wd:
        return {}

    qids = {q: title for title, q in qids_list.items() if q != ""}

    new_qids = {q: p for q, p in in_wd.items() if q not in qids.keys() and p not in qids.values()}

    newlist = {q: tt for q, tt in qids.items() if q not in in_wd.keys()}

    add_p11143_to_qids_in_wd(newlist)

    merge_qids = newlist | in_wd

    if "fix" in sys.argv:
        fix_in_wd(merge_qids, qids)

    duplicate(merge_qids)

    return new_qids


def start() -> None:

    ALL_QIDS = {}

    ALL_QIDS["other"] = sql_qids_others.get_others_qids()
    ALL_QIDS["td"] = sql_qids.get_all_qids()

    tab = ["td"]

    if "-others" in sys.argv:
        tab = ["other"]

    if "all" in sys.argv:
        tab = ["td", "other"]

    for ty in tab:
        qids_list = ALL_QIDS[ty]

        new_qids = work_qids(ty, qids_list)
        new_qids = remove_in_db_elements(new_qids, ALL_QIDS["other"], ALL_QIDS["td"])

        add_q(new_qids, ty)
