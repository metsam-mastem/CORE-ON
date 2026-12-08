# CORE-ON — Quran Knowledge Platform

> A multilingual, source-grounded research and learning platform for Qur'anic text, translations of meanings, tafsir, recitation, linguistic resources, manuscripts, visual materials, and connected knowledge.

**Architecture decision:** Platform · all discoverable languages/editions · integrity first  
**Current milestone:** foundation / v0.1.0 (PR #1 merged to `main` on 2026-12-08; five integrity tests passed; edition catalog intentionally remains empty)  
**Default branch:** main

CORE-ON is not merely a collection of downloaded books. It is a platform with three connected but independently governed layers:

1. **Content repository:** traceable, versioned editions and media.
2. **Knowledge system:** encyclopedia, terminology, concepts, citations, and knowledge graphs.
3. **Platform software:** ingestion, validation, search, comparison, offline reading, and research workflows.

## Mission

Make Qur'anic materials discoverable, traceable, comparable, and useful for study and software development without conflating the Arabic Qur'anic text with translations, transliterations, tafsir, commentary, or editorial interpretation.

## Integrity-first commitment

- No content is considered verified merely because it is available online.
- No language is declared complete without an edition-level coverage inventory.
- No data is redistributed without a verified rights basis and attribution record.
- No Arabic source text is silently normalized, rewritten, or repaired.
- No checksum is presented as proof of scholarly or textual correctness.
- Incomplete, disputed, unreviewed, and link-only resources remain explicitly labeled.
- Source snapshots, processing steps, versions, and checksums are reproducible.

## Repository map

- BOOKS/ — source texts, translations, tafsir, editions, and books
- GALLERY/ — manuscripts, mushaf pages, calligraphy, maps, and diagrams
- LIBRARY/ — external datasets, APIs, tools, and research projects
- KNOWLEDGE/ — encyclopedia, concepts, chains, and thematic forests
- SOURCES/ — source registry, provenance, licenses, and acquisition rules
- DOCUMENTATION/ — charter, manifesto, architecture, governance, quality gates, roadmap
- SCHEMAS/ — canonical data contracts and validation rules
- QUESTIONS/ — unknowns, disputed questions, and research backlog
- GLOSSARY/ — Arabic, Persian, English, and additional language terminology
- data/manifests/ — edition-level metadata manifests
- templates/ — templates for new editions and assets
- scripts/ — repeatable validation and ingestion utilities
- tests/ — automated integrity tests

## Content model

The unit of publication is an **edition**, not a language. Multiple translations in one language are separate records. Arabic text editions must identify qira'ah, riwayah, script, orthographic convention, and verse numbering where applicable. Tafsir works identify author, title, edition, and precise citation coordinates.

## Languages

Arabic, Persian, and English are the initial editorial interface languages. The content catalog is intended to include every language for which discoverable editions can be verified. It does not assume universal availability or completeness. Each language and edition has independent coverage, rights, and review status.

## Validation

Run locally:

```bash
python -m unittest discover -s tests -v
python scripts/validate_corpus.py --manifests-dir data/manifests
```

GitHub Actions runs the same checks for pushes and pull requests. The validator checks metadata, declared coverage, safe paths, rights approval status, and SHA-256 checksums. It does **not** certify legal interpretation, Qur'anic textual correctness, translation accuracy, or tafsir scholarship.

## Contribution

See DOCUMENTATION/CONTRIBUTING.md, DOCUMENTATION/DATA_GOVERNANCE.md, and DOCUMENTATION/QUALITY_GATES.md. Any change to canonical Qur'anic text, translation, or attributed scholarly position requires source evidence and independent review.
