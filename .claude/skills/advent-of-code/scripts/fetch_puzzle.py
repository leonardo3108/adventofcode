"""Print the public text of an Advent of Code puzzle (Part One only, no login).

Usage: python fetch_puzzle.py YEAR DAY

Part Two needs a logged-in session that solved Part One, so it is not fetched here:
ask the user to paste it. The text is for reading only; don't copy it into the repo.
"""

import html
import re
import sys
import urllib.request

USER_AGENT = "github.com/leonardo3108/adventofcode personal solver"


def fetch(year, day):
    url = f"https://adventofcode.com/{year}/day/{day}"
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request) as response:
        page = response.read().decode("utf-8")

    articles = re.findall(r"<article.*?</article>", page, re.S)
    if not articles:
        sys.exit(f"No puzzle text found at {url} (not released yet?)")

    parts = []
    for article in articles:
        text = re.sub(r"<li>", "* ", article)
        text = re.sub(r"</(p|h2|pre|li|ul)>", "\n", text)
        text = html.unescape(re.sub(r"<[^>]+>", "", text))
        parts.append(re.sub(r"\n{3,}", "\n\n", text).strip())
    return "\n\n".join(parts)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    print(fetch(int(sys.argv[1]), int(sys.argv[2])))
