import feedparser
from bs4 import BeautifulSoup

link = "https://www.reddit.com/r/HonkaiStarRail/.rss"
feedfromurl = feedparser.parse(link) #parses the url link

cleanedpostarr = [] #the final clean array 

#looping every post in array
for single_entry in feedfromurl.entries:
    # we want to extract these fields
    title = single_entry.title
    author = single_entry.author if "author" in single_entry else "Unknown"
    date = single_entry.published if "published" in single_entry else "Unknown"

    # reddit description content is inside entry.content[0].value
    if "content" in single_entry:
        raw_html = single_entry.content[0].value
    else:
        raw_html = ""

    #cleaning the html using BeautifulSoup
    soup = BeautifulSoup(raw_html, "html.parser")
    description = soup.get_text(strip=True)

    post = {
        "title": title,
        "author": author,
        "date": date,
        "description": description

    }
    
    #append to cleanpostarr 
    cleanedpostarr.append(post)


#printing clean array of clean posts 
for i, post in enumerate(cleanedpostarr, start=1): #enumerate for auto index and index start at 1
    print(f"Post {i}")
    print("title:", post["title"])
    print("author:", post["author"])
    print("date:", post["date"])
    print("description:", post["description"][:200], "...") # first 200 characters
    print("~" * 50) # for a fancy ~ line prints 50 of those




