import feedparser
from bs4 import BeautifulSoup

link = "https://www.reddit.com/r/HonkaiStarRail/.rss"
feedfromurl = feedparser.parse(link) #parses the url link



