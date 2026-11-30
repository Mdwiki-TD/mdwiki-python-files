"""
11p deletion syndrome
Vulvar pain
Diabetic foot infection
Kidney agenesis
Orbital compartment syndrome
Pelvic floor disorders
Perianal itching
Genital itch
Lateral canthotomy
Prostate abscess

# Etonogestrel موجودة في ويكي إنجليزية تحويلة إلى المقالة الهدف الموجودة في ويكي ميد

"""

import json
import logging

from src.pybot.pybot_helpers.td_core.td_dirs import paths

logger = logging.getLogger(__name__)

enwiki_to_mdwiki = {}
mdtitle_to_qid = {}


def make_mdwiki_list() -> None:

    ffile = paths.json_files.medwiki_to_enwiki  # "medwiki_to_enwiki.json"

    From_json = {}

    # read the file without errors
    try:
        From_json = json.loads(open(ffile, "r", encoding="utf-8-sig").read())
    except Exception as e:
        logger.info(e)
        return

    for md, en in From_json.items():
        enwiki_to_mdwiki[en] = md


make_mdwiki_list()
