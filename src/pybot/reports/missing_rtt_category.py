#!/usr/bin/python3
"""
Compares the articles listed on WikiProjectMed:List against Category:RTT
to identify pages that are missing the RTT (Ready to Translate) category.
Publishes the results — split into articles and redirects — to
User:Mr. Ibrahem/List on MDWiki.

تحديث صفحة User:Mr. Ibrahem/List

python mdwiki/mdpy/missing_rtt_category.py save

python3 $HOME/pybot/src/md_core/mdpy/missing_rtt_category.py save

python3 c9/pwb.py md_core/mdpy/missing_rtt_category save

USED IN mdwiki-jobs.yaml
"""

import logging
import re

from src.pybot.pybot_helpers.md_core_helps.apis import mdwiki_api_call
from src.pybot.pybot_helpers.mdwiki_api.mdwiki_page import CatDepth

logger = logging.getLogger(__name__)

SOURCE_PAGE = "WikiProjectMed:List"
TARGET_PAGE = "User:Mr. Ibrahem/List"
CATEGORY = "Category:RTT"

WIKILINK_RE = re.compile(r"\[\[(.*?)\]\]")
# Links with a namespace/interwiki/language prefix are not article links
NON_ARTICLE_PREFIX_RE = re.compile(
    r"\[\[(\:|)(\w{2}|\w{3}|w|en|image|file|category|template)\:",
    flags=re.IGNORECASE,
)


def extract_valid_links(page_text: str) -> list[str]:
    """Extract namespace-0 article titles from wikilinks in the source page."""
    valid_links: list[str] = []
    for match in WIKILINK_RE.finditer(page_text):
        if not NON_ARTICLE_PREFIX_RE.findall(match.group(0)):
            target = match.group(1).split("|")[0].strip()
            if target:
                valid_links.append(target)
    logger.info(f"len of valid_links: {len(valid_links)}")
    return valid_links


def split_links(valid_links: list[str], redirect_pages: list[str]) -> tuple[list[str], list[str]]:
    """Deduplicate links and separate redirect targets from regular articles."""
    seen: list[str] = []
    articles: list[str] = []
    redirects: list[str] = []

    for link in valid_links:
        normalized = link
        if link != normalized:
            logger.info(f"x1:{link},x2:{normalized}")
        if normalized not in seen:
            seen.append(normalized)
            if normalized in redirect_pages or link in redirect_pages:
                redirects.append(normalized)
            else:
                articles.append(normalized)

    logger.info(f"len of re_links: {len(redirects)}")
    logger.info(f"len of links: {len(articles)}")
    return articles, redirects


def get_category_pages(category: str = CATEGORY) -> list[str]:
    """Fetch normalized page titles belonging to the given category."""
    raw_pages = CatDepth(category, sitecode="www", family="mdwiki", depth=0, ns="0")
    pages = [page.replace("_", " ") for page in raw_pages]
    logger.info(f"len of catpages: {len(pages)}")
    if "Biceps tendon rupture" in pages:
        logger.info("Biceps tendon rupture in catpages")
    return pages


def build_report_text(missing_articles: list[str], missing_redirects: list[str]) -> str:
    """Build the wikitext report for missing articles and redirects."""
    article_lines = "\n".join([f"# [[{title}]]" for title in missing_articles])
    redirect_lines = "\n".join([f"# [[{title}]]" for title in missing_redirects])

    return (
        "Pages in [[WikiProjectMed:List]] missing [[:Category:RTT]]:\n"
        "--~~~~\n"
        "__TOC__\n\n"
        "== Articles ==\n"
        f"{article_lines}\n\n"
        "== Redirects ==\n\n"
        f"{redirect_lines}"
    )


def save_report(text: str) -> None:
    """Publish the report to the target page."""
    mdwiki_api_call.page_put(
        newtext=text,
        summary="update",
        title=TARGET_PAGE,
        nocreate=0,
    )


def main() -> None:
    """Compare WikiProjectMed:List against Category:RTT and publish the report."""
    logger.info("loading redirects_pages")

    redirects_pages = mdwiki_api_call.get_all_pages(
        "!",
        namespace="0",
        apfilterredir="redirects",
    )

    page_text = mdwiki_api_call.get_page_text(SOURCE_PAGE)
    valid_links = extract_valid_links(page_text)
    links, redirects = split_links(valid_links, redirects_pages)
    category_pages = get_category_pages(CATEGORY)

    missing_articles = [x for x in links if x not in category_pages]
    missing_redirects = [x for x in redirects if x not in category_pages]
    logger.info(f"len of list: {len(missing_articles)}")

    report_text = build_report_text(missing_articles, missing_redirects)
    logger.info(report_text)

    save_report(report_text)
