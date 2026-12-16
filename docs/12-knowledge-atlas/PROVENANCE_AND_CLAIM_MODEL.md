# Provenance and claim model

## Source record
A source record identifies one immutable archive member by archive name, original path, extension, byte length, SHA-256 (when available), source title, extraction status, and extraction artifact reference.

## Claim card
A claim is an atomic, reviewable statement. It includes:
- stable claim ID and text;
- claim type (definition, requirement, observation, hypothesis, recommendation, historical note);
- source references and exact locator (page, heading, line or byte range where available);
- evidence quotation/snippet or a concise faithful paraphrase;
- confidence and review status;
- author/curator and revision history.

## Evidence status
DISCOVERED, EXTRACTED, INDEXED, CLASSIFIED, REVIEWED, SYNTHESIZED, VERIFIED, BLOCKED, NEEDS_OCR and NEEDS_REVIEW are not interchangeable. VERIFIED requires a documented check appropriate to the claim; a text extraction alone is insufficient.

## Conflict handling
Never silently reconcile contradictory source statements. Preserve both claims, link them with CONFLICTS_WITH, record dates/versions/context, and publish a resolution note only after review. Keep superseded source content discoverable.

## Graph edge vocabulary
BROADER_THAN, NARROWER_THAN, RELATED_TO, DEPENDS_ON, IMPLEMENTS, CONTRADICTS, SUPERSEDES, DERIVED_FROM, CITES, APPLIES_TO and EXEMPLIFIES.

## Privacy and licensing
Classify personal, confidential, credential-like and organization-restricted material before indexing or sharing. Keep raw private logs local. Record license and rights status per source; UNKNOWN is not permission to redistribute.
