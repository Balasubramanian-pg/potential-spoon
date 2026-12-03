import re
import time
from ddgs import DDGS

# Phrases people actually put in early-morning driving captions
QUERIES = [
    'site:instagram.com/p/ "2015" "morning drive"',
    'site:instagram.com/p/ "2015" "early morning" "driving"',
    'site:instagram.com/p/ "2015" "5am" "driving"',
    'site:instagram.com/p/ "2015" "6am" "driving"',
    'site:instagram.com/p/ "2015" "sunrise" "driving"',
    'site:instagram.com/p/ "2015" "driving to work" "morning"',
    'site:instagram.com/p/ "2015" "early morning" "road trip"',
    'site:instagram.com/p/ "2015" "empty roads" "morning"',
]

POST_REGEX = re.compile(r"https?://(?:www\.)?instagram\.com/p/[A-Za-z0-9_-]+/")
found_urls = set()

with DDGS() as ddgs:
    for q in QUERIES:
        print(f"Searching: {q}")
        try:
            results = ddgs.text(q, max_results=30)
            for r in results:
                href = r.get("href", "")
                match = POST_REGEX.search(href)
                if match:
                    clean_url = match.gro