#!/usr/bin/python3
"""
Adds the {{#unlinkedwikibase:id=Q...}} parser function tag to MDWiki pages
that have a Wikidata QID in the database but are missing the tag in their
wikitext. This links unconnected MDWiki pages to their corresponding
Wikidata items so they appear as interlanguage links.

Usage:
    python3 c9/pwb.py pybot/wikidata_sync/unlinked_wikibase/add_unlinked_tags.py

USED IN mdwiki-jobs.yaml
"""

import logging
import re
import sys

from src.pybot.pybot_helpers.md_core_helps.bots.check_title import valid_title
from src.pybot.pybot_helpers.mdwiki_api.mdwiki_page import NewApi, md_MainPage


from src.pybot.pybot_helpers.db.mdapi_sql.services import sql_qids, sql_qids_others

logger = logging.getLogger(__name__)

api_new = NewApi("www", family="mdwiki")


def get_pages_in_use(all_pages):

    pages_has = {}
    pages_hasnt = []

    for x, ta in all_pages.items():
        qid = ta.get("pageprops", {}).get("unlinkedwikibase_id")
        if qid:
            pages_has[x] = qid
        else:
            pages_hasnt.append(x)

    logger.info(f"len of all_pages qids: {len(pages_has)}.")

    # pages_props = api_new.pageswithprop(pwppropname="unlinkedwikibase_id", max=500000)
    # pages = {x["title"]: x["value"] for x in pages_props}
    # logger.info(f"len of : {len(pages)}.")

    return pages_has, pages_hasnt


def get_qids():
    qids1 = sql_qids.get_all_qids()
    qids2 = sql_qids_others.get_others_qids()

    qids1 = {x: v for x, v in qids1.items() if v != ""}
    qids2 = {x: v for x, v in qids2.items() if v != ""}

    vals_d = {}

    for tab in [qids1, qids2]:
        for x, q in tab.items():
            if q not in vals_d:
                vals_d[q] = [x]
            elif x not in vals_d[q]:
                vals_d[q].append(x)

    qids = {v[0]: q for q, v in vals_d.items() if len(v) == 1}

    return qids, vals_d


def add_un_linked_wb(title, qid):

    page = md_MainPage(title, "www", family="mdwiki")

    if not page.exists():
        return False

    # if page.isredirect() :  return
    # target = page.get_redirect_target()

    text = page.get_text()
    # refs        = page.get_tags(tag='ref')# for x in ref: name, contents = x.name, x.contents
    # templates = page.get_templates()

    # get qid
    pattern = r"\{\{#unlinkedwikibase:id=(Q\d+)\}\}"

    if text.find("{{#unlinkedwikibase:id=") != -1:
        qid_in = ""

        m = re.search(pattern, text)
        if m:
            qid_in = m.group(1)

        logger.info(f"page already tagged.{title=}\t{qid_in=}\t{qid=}")
        return False

    tag = "{{#unlinkedwikibase:id=" + qid + "}}\n"

    newtext = tag + text.strip()

    save = page.save(newtext=newtext, summary="add tag:" + tag, nocreate=1, minor="")

    return save


def work_un(tab) -> None:
    for numb, (title, new_q) in enumerate(tab.items(), start=1):
        logger.info(f"-----------------\n: {numb}, {title=}, {new_q=}")

        if new_q:
            add_un_linked_wb(title, new_q)


def add_to_pages(pages_to_add) -> None:

    if "noadd" in sys.argv:
        return

    for n, (x, qid) in enumerate(pages_to_add.items(), start=1):
        logger.info(f"-----------------\np:{n}/{len(pages_to_add)}: t:{x}::")

        if not qid:
            logger.info("no qid")
            continue

        add_un_linked_wb(x, qid)


def pages_has_to_work(qids, pages_has) -> None:

    f_to_work = {page: qids[page] for page in pages_has if page in qids and qids[page] != pages_has[page]}

    logger.info(f"len of pages_has: {len(pages_has)}, f_to_work: {len(f_to_work)}")

    for n, (x, qid) in enumerate(f_to_work.items(), start=1):
        logger.info("-----------------")

        logger.info(f"p:{n}/{len(f_to_work)}: t:{x}::")

        if not qid:
            logger.info("no qid")
            continue

        add_un_linked_wb(x, qid)


def add_tag() -> None:

    logger.info("Get all pages...")

    qids, vals_d = get_qids()

    # all_pages = api_new.get_all_pages(start="", namespace="0", apfilterredir="nonredirects", ppprop="")
    all_pages_tab = api_new.get_all_pages_generator(
        start="",
        namespace="0",
        limit="max",
        filterredir="nonredirects",
        ppprop="unlinkedwikibase_id",
        limit_all=100000,
    )

    pages_has, pages_hasnt = get_pages_in_use(all_pages_tab)

    all_pages = [x for x in all_pages_tab if valid_title(x)]

    logger.info(f"{len(all_pages)=}, {len(pages_has)=}")

    pages_to_add = {page: qids[page] for page in pages_hasnt if page in qids}

    logger.info(f"{len(pages_hasnt)=}, {len(pages_to_add)=}")

    pages_has_to_work(qids, pages_has)

    add_to_pages(pages_to_add)

    for q, v in vals_d.items():
        if len(v) > 1:
            logger.error(f"duplicate: q:{q}, v:{v}")
