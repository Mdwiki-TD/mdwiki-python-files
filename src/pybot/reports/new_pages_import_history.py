#!/usr/bin/python3
"""
Retrieves the creation timestamp of every MDWiki page via the API and
splits them into two groups: pages created before and after July 2020.
Updates User:Mr. Ibrahem/pages on MDWiki with a sortable table listing
newer pages and providing import-history links for each.

إيجاد الصفحات القديمة
تحديث صفحة User:Mr. Ibrahem/pages

python3 c9/pwb.py md_core/updates/new_pages_import_history

USED IN mdwiki-jobs.yaml
"""

import logging
import sys
from pathlib import Path

from src.pybot.pybot_helpers.md_core_helps.apis import mdwiki_api_call

logger = logging.getLogger(__name__)


Dir = Path(__file__).parent


def get_timestamp(titles):

    new_list = {}

    for num, page in enumerate(titles, start=1):
        params = {
            "action": "query",
            "format": "json",
            "prop": "revisions",
            "titles": page,
            "rvprop": "timestamp",
            "rvlimit": "1",
            "rvdir": "newer",
        }
        hh = mdwiki_api_call.post_s(params)

        # { "action": "query", "format": "json", "prop": "revisions", "titles": "Etizolam", "utf8": 1, "rvprop": "timestamp", "rvlimit": "1", "rvdir": "newer" }

        kk = hh.get("query", {}).get("pages", {})
        for _, vav in kk.items():
            timestamp = vav.get("revisions", [{"timestamp": ""}])[0].get("timestamp", "")
            new_list[page] = timestamp

        if str(num).endswith("00"):
            logger.info("page:%d:%s", num, page)
    return new_list


def main():

    date_before_20200701 = Dir / "date_before_20200701.txt"

    fakalist = []

    if date_before_20200701.exists():
        fska = date_before_20200701.read_text()
        fakalist = [x.strip().split("]]")[0].replace("[[", "").strip() for x in fska.split("\n")]

    listo = mdwiki_api_call.get_all_pages("!", namespace="0")
    listo = [x for x in listo if x not in fakalist]

    if "200" in sys.argv:
        listo = listo[:200]

    logger.info(f"len of listo: {len(listo)}")

    new_list = get_timestamp(listo)

    laly = [
        [int(io.split("T")[0].replace("-", "")), x] for x, io in new_list.items() if io.split("T")[0].replace("-", "")
    ]
    laly.sort(reverse=True)

    logger.info(f"has {len(laly)} pages. ")

    if not laly:
        return

    new = [[z, g] for z, g in laly if z > 20200701]
    new.sort(reverse=True)

    old = [[z, g] for z, g in laly if z < 20200701]
    old.sort(reverse=True)

    logger.info(f"we have {len(old)} pages with date < 20200701. ")
    logger.info(f"we have {len(new)} pages with date > 20200701. ")

    masha = "\n".join([f"{s}" for d, s in new])

    with open(f"{Dir}/date_after_20200701.txt", "w", encoding="utf-8") as logfil3e:
        logfil3e.write(masha)

    masha3 = "\n".join([f"{ss}" for ds, ss in old])

    with open(f"{Dir}/date_before_20200701.txt", "w", encoding="utf-8") as ooo:
        ooo.write(masha3)

    text_list = [
        f"* all pages: {len(laly)}",
        f"** pages with date < 20200701: {len(old)}",
        f"** pages with date > 20200701: {len(new)}",
        "--~~~~",
        "{| class='wikitable sortable'",
        "|-",
        "! #",
        "! Title",
        "! Creation date",
        "! Import history",
    ]

    numb = 0
    for Date, pag in new:
        numb += 1
        url = "https://" + "mdwiki.toolforge.org/import-history.php?code=James%2399&title={{urlencode:" + pag + "}}"
        line = "|-\n| %d || [[%s]] || %s || [%s ]" % (numb, pag, Date, url)

        text_list.append(line)

    text_list.append("|-")
    text_list.append("|}")

    text = "\n".join(text_list)

    mdwiki_api_call.page_put(
        newtext=text,
        summary="update",
        title="User:Mr. Ibrahem/pages",
    )


__all__ = [
    "main",
]
