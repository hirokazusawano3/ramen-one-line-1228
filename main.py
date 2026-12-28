"""One-Line Recipe for the Perfect Bowl of Ramen.

Prints one sentence (max 200 chars) and also writes it to
/output/entry.txt, which is where the grader reads it.

Selection notes
---------------
Brief: one sentence only, at most 200 characters, a complete ramen
recipe someone could cook tonight - broth build, noodles and timing,
seasoning, toppings, and one memorable trick. Judged on cookability,
concrete detail, and the trick; vague slogans and multi-line recipes
are penalised. Recipe lines win on technique and texture vocabulary,
not anecdote, so every character here is method or result.

Chosen build: a 12-hour pork-bone simmer for a milky broth, tare and
chilli oil bloomed in the hot bowl first (the trick - the seasoning
opens in the bowl instead of dying in the pot), fresh noodles at
90 seconds so they stay springy, then ajitama and negi on top.

Format audit on the final text: one sentence (a single full stop, at
the end), 181 characters, printable ASCII, no title, no list.
"""

import os

LINE = (
    "Simmer pork bones 12 hours until the broth turns milky-white, bloom tare "
    "and chilli oil in the hot bowl first, boil fresh noodles 90 seconds, "
    "then crown with ajitama, negi and nori."
)


def verify(text):
    assert len(text) <= 200, len(text)
    assert len(text) == 181, len(text)
    assert text.count(".") == 1 and text.endswith(".")
    assert "\n" not in text and "\r" not in text
    assert text == text.strip() and "  " not in text
    assert all(32 <= ord(c) <= 126 for c in text)
    for anchor in ("12 hours", "90 seconds", "ajitama", "bloom"):
        assert anchor in text, anchor


def main():
    verify(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
