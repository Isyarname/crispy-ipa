# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com),
and this project adheres to [Semantic Versioning](https://semver.org).

## [Unreleased]

## [0.2.2] - 2026-12-05

### Added
- `Transcriber.transcribe_tokens()` method for token-by-token transcription returning `(token, ipa)` pairs.
- `is_word_token()` helper exposed in the public API to distinguish word tokens from whitespace and punctuation.

### Fixed
- Transcribe suffixes with preceding stem context in fallback rules.

## [0.2.1] - 2026-11-27

### Fixed
- Added ɝ->ɜɹ normalization before vowels
- Added q and word-final que transcription as /k/
- Preferred ɔ variant when both ɑ and ɔ are listed in dictionary
- Rules now prioritize longer patterns regardless of declaration order

## [0.2.0] - 2026-11-25

### Removed
- **Breaking:** `Transcriber.get_eng_to_ipa_rules()`. Use `crispy_ipa.eng_to_ipa_rules.rules` for the DSL source.

### Fixed
- Transcribe `-ed` suffix as `/ɪd/` after `t` and `d` in fallback phonetic rules.

## [0.1.1] - 2026-11-22

### Fixed
- Added context-sensitive vowel rules (`i -> aɪ`) for `-izer`/`-iser`, `-izing`/`-ising`, and `-ization`/`-isation` suffixes so segmented words (such as *dockerizing*) transcribe accurately.

## [0.1.0] - 2026-11-22

### Added
- Support for case-insensitive and exact-case `custom_vocabulary` overrides.

### Fixed
- Corrected prevocalic `/ɝ/` and `/ɜr/` -> `/ɜɹ/` transcription errors in the base phonetic dictionary.
