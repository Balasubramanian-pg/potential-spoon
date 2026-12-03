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
    'site:instagram.com/p/ "2015" "early mornin