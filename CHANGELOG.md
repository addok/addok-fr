## 1.2.0 (2026-12-30)

### Breaking changes

- Drop Python 3.9 support (end of life since October 2025) (#[10](https://github.com/addok/addok-fr/pull/10))

### Changes

- Each process uses up to 84 MB less memory. The `PHONEMICIZE_CACHE_SIZE` setting, which had no effect, is removed (#[11](https://github.com/addok/addok-fr/pull/11))

## 1.1.0 (2025-11-01)

The data must be imported again: some words are written differently in the index.

### New features

- Many more abbreviations (#[4](https://github.com/addok/addok-fr/pull/4), #[6](https://github.com/addok/addok-fr/pull/6), #[9](https://github.com/addok/addok-fr/pull/9))

### Changes

- More words that sound the same are recognized, with more silent letters (#[3](https://github.com/addok/addok-fr/pull/3), #[9](https://github.com/addok/addok-fr/pull/9))
- The memory used to remember the words is limited (#[7](https://github.com/addok/addok-fr/pull/7))
- Require Python 3.9 or later (#[5](https://github.com/addok/addok-fr/pull/5))
- The license is now MIT, instead of WTFPL (#[5](https://github.com/addok/addok-fr/pull/5))

## 1.0.1 (2017-06-14)

### Changes

- Remove a non-breaking space from the file of the abbreviations

## 1.0.0 (2017-04-18)

First version, for addok 1.0.
