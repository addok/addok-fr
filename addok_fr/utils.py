import re
from functools import lru_cache

RULES = (
    ("(?<=a)(mp|nd|nt)s?$", "n"),  # champ(s) > cham
    (r"([aeiouy])mp(?=[^aeiouyr])", r"\1n"),  # champvallon -> chanvalon
    (r"ngt(?=[aeiouy])", "nt"),  # vingtieme > vintieme
    (r"ngt", "n"),  # vingt > vin
    ("((?<=[^g])g|^g)(?=[eyi])", "j"),
    ("(?<=g)u(?=[aeio])", ""),
    (r"(?<=ei)gn([aeiouy])", r"ni\1"),  # seigneur -> senieur (only after ei specifically)
    (r"je([aeiouy])", r"j\1"),  # georges -> jorj
    ("c(?=[^hieyw])", "k"),
    (r"anc$", "an"),  # blanc -> blan
    ("((?<=[^s])ch|(?<=[^0-9])c)$", "k"),  # final "c", "ch",
    # but not "sch" and not 10c.
    ("(?<=[aeiouy])s(?=[aeiouy])", "z"),
    ("((?<=[^0-9])q|^q)u?", "k"),
    ("cc(?=[ie])", "s"),  # Others will hit the c => k and deduplicate
    ("ck", "k"),
    ("ph", "f"),
    ("th$", "te"),  # This t sounds.
    ("(?<=[^sc0-9])h", ""),
    ("^h(?=.)+", ""),
    ("sc", "s"),
    ("sh", "ch"),
    ("((?<=[^0-9])w|^w)", "v"),
    ("c(?=[eiy])", "s"),
    (r"((?<=[^0-9])y|^y)", "i"),  # also handle y at beginning
    ("esn", "en"),
    (r"eim( |$)", "aim"),  # pforzheim -> pforzaim
    (r"(ae|ei)(?=\w)", "e"),  # improved ae/ei handling
    (r"oeufs( |$)", "eu"),  # special case for oeufs
    (r"oeu?(?=\w)", "eu"),  # oe/oeu -> eu
    ("(?<=[^0-9])s$", ""),
    ("(?<=u)l?x$", ""),  # eaux, eux, aux, aulx
    ("(?<=u)lt$", "t"),
    ("(?<=[a-z])[dg]$", ""),
    ("(?<=[^es0-9])t$", ""),
    ("(?<=[aeiou])(m)(?=[pbgft])", "n"),  # m -> n before labial/dental consonants (e.g., impossible -> inpossible)
    ("(?<=[a-z]{2})(e$)", ""),  # Remove "e" at last position only if
                                # it follows two letters?
    (r"(?<=[aeiouy])n[dt](?=[^aeiouyr])", "n"),  # montbon -> monbon
    (r"([a-z])\1+", r"\1"),  # Remove duplicate letters (one or more repetitions)
)
COMPILED = list((re.compile(pattern), replacement) for pattern, replacement in RULES)


@lru_cache(maxsize=10_000)  # The frequent words, in about 2 MB for each process.
def phonemicize_word(word):
    for pattern, repl in COMPILED:
        word = pattern.sub(repl, word)
    return word


def phonemicize(s):
    """Very lite French phonemicization. Try to remove every letter that is not
    significant."""
    return s.update(phonemicize_word(str(s)))
