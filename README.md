# addok-fr

An [addok](https://github.com/addok/addok) plugin for the French language: abbreviations, and words
that sound the same.

## What it does

- **Abbreviations**: "av" is read as "avenue", "bd" as "boulevard", "8e" as "huitième". They are in
  [one file](https://github.com/addok/addok-fr/blob/main/addok_fr/resources/synonyms.txt).
- **Words that sound the same**: each word is replaced by the way it sounds, so that some spelling
  mistakes do not matter. "quai" and "kai" both become `kai`, and "phare" becomes `far`.

It is only about the language. For the way addresses are written in France, use it with
[addok-france](https://github.com/addok/addok-france).

## Installation

    pip install addok-fr

## Configuration

The abbreviations need no configuration. For the words that sound the same, add `phonemicize` at the
end of `PROCESSORS_PYPATHS`, in the [configuration file](https://addok.readthedocs.io/en/latest/config/) of addok:

```python
PROCESSORS_PYPATHS = [
    'addok.helpers.text.tokenize',
    'addok.helpers.text.normalize',
    'addok.helpers.text.flag_housenumber',
    'addok.helpers.text.synonymize',
    'addok_fr.phonemicize',
]
```

The plugin changes the index: run `addok reset`, and import your data again.

To check that it works, `TOKENIZE` shows how addok reads a text, in `addok shell`:

```
> TOKENIZE bd du phare
boulevar du far
```

## More

- [Changelog](https://github.com/addok/addok-fr/blob/main/CHANGELOG.md)
- [Documentation of addok](https://addok.readthedocs.io/en/latest/)
- Ask a question on the [forum](https://forum.geocommuns.fr/c/adresses/addok-le-geocodeur/17), in
  French or in English
- Report a problem in the [issues of addok](https://github.com/addok/addok/issues)

addok-fr is released under the MIT License.
