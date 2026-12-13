"""Build index.html from template.html: the 22 language buttons, the embedded
Param2-Translate samples (samples.json, real model output) and a Google Fonts
subset covering every non-Latin glyph the page shows.  Run: python3 build/build.py"""
import json
import os
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
LANGS = [  # (html lang, model code, English name, native name)
    ("as", "asm_Beng", "Assamese", "অসমীয়া"), ("bn", "ben_Beng", "Bengali", "বাংলা"),
    ("brx", "brx_Deva", "Bodo", "बड़ो"), ("doi", "doi_Deva", "Dogri", "डोगरी"),
    ("gu", "guj_Gujr", "Gujarati", "ગુજરાતી"), ("hi", "hin_Deva", "Hindi", "हिन्दी"),
    ("kn", "kan_Knda", "Kannada", "ಕನ್ನಡ"), ("ks-Arab", "kas_Arab", "Kashmiri", "کٲشُر"),
    ("gom", "gom_Deva", "Konkani", "कोंकणी"), ("mai", "mai_Deva", "Maithili", "मैथिली"),
    ("ml", "mal_Mlym", "Malayalam", "മലയാളം"), ("mni-Mtei", "mni_Mtei", "Manipuri", "ꯃꯤꯇꯩ"),
    ("mr", "mar_Deva", "Marathi", "मराठी"), ("ne", "npi_Deva", "Nepali", "नेपाली"),
    ("or", "ory_Orya", "Odia", "ଓଡ଼ିଆ"), ("pa", "pan_Guru", "Punjabi", "ਪੰਜਾਬੀ"),
    ("sa", "san_Deva", "Sanskrit", "संस्कृतम्"), ("sat", "sat_Olck", "Santali", "ᱥᱟᱱᱛᱟᱲᱤ"),
    ("sd-Deva", "snd_Deva", "Sindhi", "सिन्धी"), ("ta", "tam_Taml", "Tamil", "தமிழ்"),
    ("te", "tel_Telu", "Telugu", "తెలుగు"), ("ur", "urd_Arab", "Urdu", "اردو"),
]
FAMILIES = ["Noto Sans Devanagari", "Noto Sans Bengali", "Noto Sans Gujarati", "Noto Sans Gurmukhi",
            "Noto Sans Kannada", "Noto Sans Malayalam", "Noto Sans Oriya", "Noto Sans Tamil",
            "Noto Sans Telugu", "Noto Naskh Arabic", "Noto Sans Ol Chiki", "Noto Sans Meetei Mayek"]

samples = json.load(open(os.path.join(HERE, "samples.json"), encoding="utf-8"))
assert len(LANGS) == 22 and all(c in s["t"] for _, c, _, _ in LANGS for s in samples["sents"])

items = "\n".join(f'      <li><button type="button" lang="{h}" data-code="{c}" title="{e}" aria-pressed="false">{n}</button></li>'
                  for h, c, e, n in LANGS)
shown = "".join(n for *_, n in LANGS) + "".join(t for s in samples["sents"] for t in s["t"].values())
glyphs = "".join(sorted({ch for ch in shown if ord(ch) > 0x7F}))
url = ("https://fonts.googleapis.com/css2?" + "&".join("family=" + f.replace(" ", "+") for f in FAMILIES)
       + "&display=swap&text=" + quote(glyphs))

html = (open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
        .replace("__SCRIPTS_LIST__", items)
        .replace("__SCRIPTS_URL__", url.replace("&", "&amp;"))
        .replace("__SAMPLES__", json.dumps(samples, ensure_ascii=False)))
assert "__" not in html.replace("__init__", ""), "unfilled placeholder"
open(os.path.join(HERE, "..", "index.html"), "w", encoding="utf-8").write(html)
print(f"index.html: {len(html):,} chars, {len(glyphs)} subset glyphs, font URL {len(url):,} chars")
print(url)
