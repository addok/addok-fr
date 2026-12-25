# addok-fr

Addok plugin for improved French geocoding with phonetic normalization and French-specific synonym handling.

## Features

- **Phonetic normalization**: French-optimized phonetic processor that handles typos and spelling variations in address searches
- **French synonyms**: Pre-configured synonym database for common French address terms (rue, avenue, boulevard, etc.)

## Installation

    pip install addok-fr


## Configuration

### Enable the phonemicize processor

Add `phonemicize` into PROCESSORS_PYPATHS:

```python
PROCESSORS_PYPATHS = [
    …,
    'addok_fr.phonemicize'
]
```
