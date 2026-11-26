# Arabic Text Cleaner

A small open-source Python utility for normalizing Arabic text for search and text-processing workflows.

## Features
- Normalize common Arabic letter variants (أ/إ/آ → ا, ى → ي)
- Optionally remove diacritics and tatweel
- Collapse repeated whitespace
- Simple command-line interface

## Requirements
Python 3.9+

## Usage
```bash
python arabic_cleaner.py "إختبار  النصّ العربي"
python arabic_cleaner.py --keep-diacritics "النصّ العربي"
```

## Development
Run tests:
```bash
python -m unittest discover -s tests
```

## License
MIT. See [LICENSE](LICENSE).
