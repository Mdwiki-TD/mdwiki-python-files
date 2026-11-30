#!/usr/bin/python3
"""
Validates translated article targets across all Wikipedia language editions.
For each entry in the pages table, checks whether the target page still
exists, has been deleted, or has become a redirect. Updates the database
with new redirect targets and marks deleted pages, then posts a summary
report to User:Mr. Ibrahem/tofix on MDWiki.

التحقق من المقالات التحويلات أو المحذوفة في الويكيات

python3 c9/pwb.py pybot/db_maintenance/check_translated_targets.py -lang:ur

python3 c9/pwb.py pybot/db_maintenance/check_translated_targets.py test

USED IN mdwiki-jobs.yaml
"""

import logging
import sys
import time

import tqdm

from src.pybot.pybot_helpers.check_titles_helps import find_pages_exists, get_new_target_log, wikipage
from src.pybot.pybot_helpers.db.mdapi_sql.services import sql_for_mdwiki
from src.pybot.pybot_helpers.mdwiki_api.mdwiki_page import md_MainPage

logger = logging.getLogger(__name__)

skip_by_lang = {
    "ar": ["الأنسولين"],
}


def get_langs_tabs():

    que = 'select id, title, lang, target from pages where target != "";'

    lang_to_get = ""
    for arg in sys.argv:
        arg, _, value = arg.partition(":")
        if arg == "-lang":
            lang_to_get = value

    langs = {}

    logger.info(que)

    for tab in sql_for_mdwiki.mdwiki_sql_dict(que):
        lang = tab["lang"]
        if lang not in langs:
            langs[lang] = []
        langs[lang].append(tab)

    if lang_to_get in langs:
        langs = {lang_to_get: langs[lang_to_get]}

    return langs


def add_text(tab) -> None:

    if not tab:
        return

    date = time.strftime("%Y-%m-%d", time.gmtime())

    wikitext = f"== {date} ==\n"
    wikitext += "{|\n|-\n! lang !! target !! new_target\n|-\n"

    for x in tab:
        wikitext += f"|-\n| {x[0]} || [[:{x[0]}:{x[1]}]] || [[:{x[0]}:{x[2]}]]\n"

    wikitext += "|}\n"

    logger.info(wikitext)
    itle = "User:Mr. Ibrahem/tofix"

    page = md_MainPage(itle, "www", family="mdwiki")

    text = page.get_text()
    newtext = f"{wikitext}\n{text}"

    page.save(newtext=newtext, summary="update", nocreate=0)


def start() -> None:

    deleted_pages = []
    to_set = {}
    text = []

    langs = get_langs_tabs()

    for lang, tabs in langs.items():
        logger.info(f"lang:{lang}, has {len(tabs)} tabs")

        titles = [x["target"] for x in tabs]

        pages = find_pages_exists(lang, titles)

        missing = [x for x, v in pages.items() if not v]
        redirects = [x for x, v in pages.items() if v == "redirect"]

        logger.info(f"lang:{lang}, missing:{len(missing)}, redirects:{len(redirects)}")

        new_tabs = [tab for tab in tabs if tab["target"] in missing or tab["target"] in redirects]

        logger.info(f"lang:{lang}, has {len(new_tabs)} new tabs")

        for tab in tqdm.tqdm(new_tabs):
            iid, lang, target = tab["id"], tab["lang"], tab["target"]

            skip_it = skip_by_lang.get(lang, {})

            if target in skip_it:
                logger.info(f"skip {target}")
                continue

            new_target = ""

            if target in missing and "onlyredirect" not in sys.argv:
                logger.info(f'page "{target}" not exists in {lang}')
                deleted, new_target = get_new_target_log(lang, target)
                if deleted:
                    logger.info(f'page "{target}" deleted in {lang}')
                    deleted_pages.append(iid)

            elif target in redirects:
                page = wikipage(target, lang, family="wikipedia")
                new_target = page.get_redirect_target()

            if new_target:
                page2 = wikipage(new_target, lang, family="wikipedia")

                if page2.exists():
                    if page2.isredirect():
                        logger.info(f"set_target_where_id() new_target:{new_target}, old target:{target}")

                        to_set[iid] = new_target
                        # sql_for_mdwiki.set_target_where_id(new_target, iid)

                        text.append([lang, target, new_target])
                # else:
                # logger.info(f'page "{new_target}" deleted from {lang}')
                #     deleted.append(iid)

    logger.info(f"len of to_set {len(to_set)}")

    for iid, new_target in to_set.items():
        logger.info(f"set_target_where_id() new_target:{new_target}, old iid:{iid}")
        sql_for_mdwiki.set_target_where_id(new_target, iid)

    logger.info(f"len of deleted_pages {len(deleted_pages)}")
    logger.info(f"len of text {len(text)}")

    for iid in deleted_pages:
        sql_for_mdwiki.set_deleted_where_id(iid)

    if text:
        add_text(text)


if __name__ == "__main__":
    start()
