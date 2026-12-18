# Notes on the room of batch p2-5 (arm C)

Run on FORUM `7af53a7` (deviations 1 and 3) and transitsieve `5a1a3b9`. Table B, three models: in the first round of
ballots Gemini 4 Neon and Claude Opus 5.5 approved version 4 (both counted), GPT-6.2 Sol rejected; the table accepted
version 4 in round 1 and the run ended there (368,078 tokens, 1.4516 USD). The first round's rule (each section needs
an approver who did not write it) was the same before deviation 3, so this acceptance did not depend on it; in p2-1 to
p2-4 nobody approved in round 1.

The batch's check then failed: "KNLPJ-1: 2.7 σ is not in its dossier". The sentence, in the list item
"**DHHCL-1 (13) vs KNLPJ-1 (14).**", reads "KNLPJ-1's smaller centroid shift (`0.6 σ` against `2.7 σ`)": 0.6 σ is
KNLPJ-1's centroid shift, 2.7 σ DHHCL-1's, both as their dossiers show them. The check held the sentence to the one
member it names. The batch fell back to arm B's order (`Ranking C/p2-5`, `"fallback": true`). Under deviation 4 the
kept report was checked again: ok, no problem (`BatchRevision p2-5/dev4`, `Ranking C/p2-5/dev4`).
