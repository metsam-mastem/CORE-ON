# Edition manifests

Place one JSON manifest per source edition in this directory. A manifest is the authoritative record for one specific text, translation, tafsir, audio collection, image collection, book, or linguistic dataset.

Do not put an edition into a redistributable corpus until:
- its canonical source and exact edition are identified;
- rights status is explicitly approved for redistribution or verified public domain;
- attribution requirements are recorded;
- coverage is measured against a declared unit inventory;
- every distributed file has a SHA-256 digest;
- independent content review is complete where required.

Use `templates/edition-manifest.example.json` as the starting point. The validator checks metadata and file integrity; it does not certify religious, textual, linguistic, legal, or scholarly correctness.
