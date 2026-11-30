#!/usr/bin/python3
"""
Rebuilds and updates the local QID tracking lists (qids and qids_others
tables). Compares the full set of MDWiki pages against what is already
stored, looks up QIDs from Wikidata for any missing entries, adds new
title-QID pairs to the database, and tags newly discovered pages with
the unlinked wikibase tag on MDWiki.

Usage:
# python3 c9/pwb.py td_core/td_other_qids/build_qid_tables -td add
# python3 c9/pwb.py td_core/td_other_qids/build_qid_tables -others add
# python3 c9/pwb.py td_core/td_other_qids/build_qid_tables add

USED IN mdwiki-jobs.yaml
"""

import logging
import sys

from wikidata_sync.unlinked_wikibase.add_unlinked_tags import work_un

from src.pybot.pybot_helpers.db.mdapi_sql.services import sql_qids, sql_qids_others
from src.pybot.pybot_helpers.td_core.td_other_qids.qids_help import (
    check_qids,
    get_o_qids_new,
    get_pages_to_work,
)

logger = logging.getLogger(__name__)


def remove_in_db_elements(qids_x, list_1, list_2):

    n_qids = {}

    for qid, title in qids_x.items():
        if list_1.get(title) == qid:
            continue

        if list_2.get(title) == qid:
            continue

        n_qids[qid] = title

    logger.info(f" new len: {len(n_qids):,}")

    return n_qids


def add_q(new_qids, ty) -> None:

    logger.info(f"len of new_qids: {len(new_qids)}")

    if len(new_qids) == 0:
        return

    if len(new_qids) < 10:
        logger.info("\n".join([f"{k}:{v}" for k, v in new_qids.items()]))

    logger.info('add "addq" to sys.argv to add them to qids')

    if ty == "other":
        sql_qids_others.add_titles_to_qids(new_qids, add_empty_qid=True)
    else:
        sql_qids.add_titles_to_qids(new_qids, add_empty_qid=True)


def work_qids(ty, qids_list):

    # qids_list = { x: y for x, y in qids_list.items() if y != ''}

    work_list, all_pages = get_pages_to_work(ty)

    o_qids = check_qids(work_list, all_pages, ty)
    o_qids = {x: v for x, v in o_qids.items() if x in work_list}

    new_qids = get_o_qids_new(o_qids, qids_list)

    logger.info(f"new len of new_qids:{len(new_qids)}")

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
        work_un(new_qids)

        new_qids = remove_in_db_elements(new_qids, ALL_QIDS["other"], ALL_QIDS["td"])

        add_q(new_qids, ty)
