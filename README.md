# CORE-ON — Quran Knowledge & Research Library

> A source-grounded, multilingual, versioned knowledge system for Qur'anic text, translations of meanings, tafsir, recitation, linguistic resources, manuscripts, visual materials, and linked concepts.

**Status:** foundation / v0.1.0  
**Default branch:** main  
**Data policy:** no corpus is redistributed until its source, edition, completeness, integrity, and redistribution terms have been reviewed.

## Mission

CORE-ON makes Qur'anic materials discoverable, traceable, comparable, and useful for study and software development without conflating the Arabic Qur'anic text with translations, transliterations, tafsir, commentary, or editorial interpretation.

## Repository map

- BOOKS/ — editions, source texts, translations, and books
- GALLERY/ — images, manuscripts, mushaf pages, calligraphy, maps, diagrams
- LIBRARY/ — datasets, APIs, tools, and external resources
- KNOWLEDGE/ — encyclopedia, concepts, chains, and thematic forests
- SOURCES/ — source registry, provenance, licenses, and acquisition rules
- DOCUMENTATION/ — charter, manifesto, architecture, guides, roadmap, change log
- SCHEMAS/ — canonical data contracts and validation rules
- QUESTIONS/ — unknowns, disputed questions, and research backlog
- GLOSSARY/ — Arabic, Persian, and English terminology

## Editorial and data integrity rules

1. Preserve source text; never silently normalize, rewrite, or repair Qur'anic text.
2. Keep Arabic source, translation, transliteration, tafsir, and editorial notes in separate fields and conceptual layers.
3. Every imported asset needs a stable source URL, retrieval date, edition/version, language, rights statement, attribution, and checksum.
4. An absent verse, footnote, page, or translation remains explicitly absent; never fabricate completeness.
5. Verse records use a stable surah:ayah reference and are checked against the canonical chapter/verse inventory.
6. Record qira'ah, riwayah, script, orthographic convention, and basmala handling where applicable.
7. A repository's software license is not automatically the license of its data.
8. Label scholarly disagreement and distinguish established facts from interpretations and open questions.

## Initial scope

The first milestone is a verified content architecture and source/licensing registry. Corpus ingestion is a separate, repeatable pipeline added edition by edition after rights and integrity checks.

## Languages

The initial editorial interface is Arabic, Persian, and English. The content catalog is multilingual and includes each language for which a complete, traceable, lawfully redistributable edition can be verified. Coverage is edition-specific; universal coverage is not assumed.

## Contribution

See DOCUMENTATION/CONTRIBUTING.md. Contributions that change canonical Qur'anic text or a translation require source evidence and independent review.