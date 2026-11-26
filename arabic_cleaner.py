#!/usr/bin/env python3
"""Normalize Arabic text with a small, dependency-free CLI."""
import argparse
import re

_DIACRITICS = re.compile(r"[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed]")

def clean_arabic(text: str, *, remove_diacritics: bool = True, remove_tatweel: bool = True) -> str:
    """Return normalized Arabic text, leaving unrelated characters intact."""
    text = text.replace("أ", "ا").replace("إ", "ا").replace("آ", "ا")
    text = text.replace("ى", "ي")
    if remove_tatweel:
        text = text.replace("ـ", "")
    if remove_diacritics:
        text = _DIACRITICS.sub("", text)
    return re.sub(r"\s+", " ", text).strip()


def main() -> None:
    parser = argparse.ArgumentParser(description="Normalize Arabic text.")
    parser.add_argument("text", help="Text to clean")
    parser.add_argument("--keep-diacritics", action="store_true", help="Keep Arabic diacritics")
    parser.add_argument("--keep-tatweel", action="store_true", help="Keep tatweel character")
    args = parser.parse_args()
    print(clean_arabic(args.text, remove_diacritics=not args.keep_diacritics,
                       remove_tatweel=not args.keep_tatweel))

if __name__ == "__main__":
    main()
