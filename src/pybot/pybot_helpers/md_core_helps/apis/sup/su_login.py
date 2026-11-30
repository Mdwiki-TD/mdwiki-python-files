"""
from src.pybot.pybot_helpers.md_core_helps.apis.sup.su_login import get_mwclient_site
"""

import logging
import os
import sys
from http.cookiejar import MozillaCookieJar

import mwclient
import mwclient.errors
import requests
from mwclient.client import Site

from src.pybot.pybot_helpers.md_core_helps.apis.sup.cookies_bot import get_file_name

logger = logging.getLogger(__name__)

user_agent = "WikiProjectMed Translation Dashboard/1.0 (https://mdwiki.toolforge.org/; tools.mdwiki@toolforge.org)"


def get_mwclient_site(lang, family, username: str, password: str) -> None | Site:
    cookies_file = get_file_name(lang, family, username)

    domain = f"{lang}.{family}.org"

    cookie_jar = MozillaCookieJar(cookies_file)

    connection = requests.Session()
    connection.headers["User-Agent"] = user_agent

    if os.path.exists(cookies_file):
        logger.info("loading cookies")
        try:
            # Load cookies from file, including session cookies
            cookie_jar.load(ignore_discard=True, ignore_expires=True)
            connection.cookies = cookie_jar  # type: ignore # Tell Requests session to use the cookiejar.
        except Exception as e:
            logger.error("Could not load cookies: %s" % e)

    if "dopost" in sys.argv:
        site = Site(domain, clients_useragent=user_agent, pool=connection)
    else:
        try:
            site = Site(domain, clients_useragent=user_agent, pool=connection)
        except Exception as e:
            logger.error(f"Could not connect to ({domain}): %s" % e)
            return None

    if not site.logged_in:
        logger.info(f"logging in to ({domain}), username: {username}")
        try:
            site.login(username=username, password=password)
        except mwclient.errors.LoginError as e:
            logger.error(f"Could not login to ({domain}): %s" % e)

    if site.logged_in:
        logger.info(f"logged in as {site.username} to ({domain})")

    # Save cookies to file, including session cookies
    cookie_jar.save(ignore_discard=True, ignore_expires=True)

    return site


__all__ = [
    "get_mwclient_site",
]
