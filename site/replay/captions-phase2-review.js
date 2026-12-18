// Review before the Phase 2 freeze, first run (room transitsieve-review-phase2, task review-phase2): two tables, both
// ended on the budget; no ballot, no comparison, no final round, no result. What differs from review to review, beside
// the captions.
// The models' names are this run's own: M1 anthropic/claude-opus-5-5, M2 google/gemini-4-neon, M3 openai/gpt-6.2-sol
// (the scripts' `by` and the models' own words, "Per M2's note #1339"). The export's snapshot.run and roll call are the
// room's second run's, where M2 and M3 are the other way round: build.py passes neither on, R.run states this run.
const R = {
  base: 'B', ver: 11, verdict: 's11', first: 'm:d5b3', ask: null,
  // this run as snapshot.run would hold it: the aliases as above; budget, rounds, how each table ended, tokens and cost
  // from the room's own lines (the start, "Table B finished (budget used up) …", "Table A finished …", "Run finished …")
  run: { aliases: { 'anthropic/claude-opus-5-5': 'M1', 'google/gemini-4-neon': 'M2', 'openai/gpt-6.2-sol': 'M3' }, rounds: 2, budget: { tokens: 1000000, usd: 10 },
    usage: { tokens: 924933, costUsd: 4.9117 }, tables: { A: { ended: 'budget', usage: { tokens: 467082, costUsd: 2.8281 } }, B: { ended: 'budget', usage: { tokens: 457851, costUsd: 2.0836 } } } },
  // the room's lines: its defaults (not shown), the task, the start, the end of table B, of table A and of the run; the
  // eight lines after it belong to the second run (captions-phase2-followup.js)
  lines: ['skip', 'L0', 'L1', 'L2', 'L3', 'L7', ...Array(8).fill('skip')],
  view: { L2: 'B', L3: 'A', L7: 'B' }, plan: ['L2', 'L3'], look: { L2: 's11', L3: 's8' },
  chap: { 'm:d5b3': 1, 'm:8f75': 2, 'v:B1': 3, L2: 4, K1: 5 },
  spot: { 'v:B7': 'What is missing for Phase 2', 'v:A4': 'Finding P1 (blocks)', 'v:A5': 'Finding D1 (blocks)', 'v:B8': 'Open freeze check' }, slow: ['v:B7', 'v:A5'],
  afterTitle: ['Nach dem Lauf: was aus den Punkten wurde', 'After the run: what became of the items'],
  // What followed the run (the record's hand-written notes.md, which gives the day and no time; K3 is the room's own
  // line about the second task, in the export).
  after: [
    { key: 'K1', clock: ['17.12.', 'Dec 17'], tone: 'ok', chip: ['geprüft', 'checked'], text: ['Der Eigentümer prüft an seinem Checkout: `git diff f81893def229..eb698f7bc629` über die eingefrorenen Pfade ist leer.', 'The owner checks on his checkout: `git diff f81893def229..eb698f7bc629` over the frozen paths is empty.'] },
    { key: 'K2', clock: ['17.12.', 'Dec 17'], chip: ['geändert', 'changed'], text: ['R-B1: die Datei `config/arm-b-p2.toml`, deren SHA-256 die Präregistrierung nennt. R-B2: `src/transitsieve/phase2/budget.py` prüft vor jedem bezahlten Lauf die Ausgaben von Arm B und C gegen 60 €. N-B2: Arm B verweigert in Phase 2 die Anmeldung über ein Abonnement.', 'R-B1: the file `config/arm-b-p2.toml`, whose SHA-256 the preregistration names. R-B2: `src/transitsieve/phase2/budget.py` checks the spend of arms B and C against €60 before every paid run. N-B2: in Phase 2 arm B refuses a subscription’s sign-in.'] },
    { key: 'K3', clock: ['17.12. 21:16', 'Dec 17, 21:16'], chip: ['zweiter Lauf', 'second run'], text: ['Im selben Raum entsteht die Aufgabe für die Nachprüfung, am Commit `617a5d352f5b`. Sie soll die Änderungen prüfen und das Urteil schreiben.', 'In the same room the task of the follow-up review is created, at commit `617a5d352f5b`. It is to check the changes and write the verdict.'] },
  ],
  where: { L7: ['FORUM', 'FORUM'], end: ['Tisch B', 'Table B'], K1: ['jea', 'jea'], K2: ['jea', 'jea'], K3: ['jea', 'jea'], sum: ['Rückblick', 'Summary'] },
  sum: { title: ['Wie der erste Lauf verlief', 'How the first run went'], video: ['Der erste Lauf auf einen Blick.', 'The first run at a glance.'],
    note: ['Die Schritte nach dem Lauf stammen aus notes.md des Protokolls.', 'The steps after the run are taken from the record’s notes.md.'] },
};
// Captions per recorded event: [de, en]. Every statement is taken from the room's record (export.json); K1 and K2 from
// its hand-written notes.md.
const CAP = {
'L0':['Die Prüfung vor dem Einfrieren von Phase 2, am Commit eb698f7bc629. Sie entscheidet, ob die Präregistrierung unterschrieben und die acht Batches gezogen werden dürfen. Das Urteil lautet ASSENT oder REQUIRED CHANGES.','The review before the freeze of Phase 2, at commit eb698f7bc629. It decides whether the preregistration may be signed and the eight batches drawn. The verdict is ASSENT or REQUIRED CHANGES.'],
'L1':['Der Lauf startet an zwei Tischen zugleich. Tisch A: die Modelle schreiben reihum. Tisch B: alle schreiben. Budget: 1.000.000 Tokens, je Tisch 45 % davon.','The run starts at two tables at once. Table A: the models take turns. Table B: all write. Budget: 1,000,000 tokens, 45 % of it for each table.'],
'm:d5b3':['Auftakt an Tisch A: Jedes Modell sagt zuerst, wie es den Auftrag versteht, und macht dann Vorschläge.','Kickoff at table A: each model first says how it understands the brief, then makes proposals.'],
'm:02cf':['M1 schlägt an Tisch A vor, das Lesen aufzuteilen: Jedes Modell hat acht Lesezugriffe.','M1 proposes at table A to split the reading: each model has eight reads.'],
'm:1b55':['M1 fragt alle: Kann die Sandbox die Git-Geschichte lesen oder nur den Stand der Dateien?','M1 asks everyone: can the sandbox read the git history, or only the tree?'],
'm:a647':['M1 schlägt vor: Jeder Befund nennt Datei und Funktion oder Zeile und sagt, ob er blockiert. Was niemand gelesen hat, steht unter „not checked“.','M1 proposes: each finding names file and function or line and says whether it blocks. What nobody has read goes under “not checked”.'],
'm:d122':['M3 schlägt vor, die Importe von jedem Arm aus zu verfolgen. Ein bestandener Test belege nur die Wege, die er abdeckt.','M3 proposes tracing the imports from every arm. A passing test supports only the paths it covers.'],
'm:e2f2':['Auch an Tisch B schlägt M1 eine Aufteilung vor: M1 die Prüfsummen und decide.py, M2 die Ziehung und die Verblindung, M3 die drei Arme.','At table B too, M1 proposes a split: M1 the digests and decide.py, M2 the draw and the blinding, M3 the three arms.'],
'm:ed72':['M1 fragt an Tisch B: Hat jemand einen Weg gefunden, die Commit-Geschichte zu lesen?','M1 asks at table B: has anyone found a way to read the commit log?'],
'm:8f75':['An Tisch A stimmt M3 gegen die Aufteilung: Sein Anteil umfasse mehr als acht Dateien. Auch M2 stimmt dagegen, der Vorschlag wird kein Beschluss.','At table A, M3 votes against the split: its share names more than eight files. M2 votes against it too, and the proposal does not become a decision.'],
'd:A:1':['Tisch A fasst fünf Beschlüsse, alle einstimmig: wie ein Befund aussieht, die Importe verfolgen, die fünf Entscheidungen des Eigentümers als gesetzt führen, die Prüfsummen früh per Skript nachrechnen.','Table A takes five decisions, all unanimous: what a finding looks like, trace the imports, record the owner’s five decisions as fixed, recompute the digests by script early.'],
'm:95d6':['M2 antwortet an Tisch B: Unter den Dateien ist kein .git-Verzeichnis und keine Commit-Geschichte. Die Grenze soll im Dokument stehen.','M2 answers at table B: there is no .git directory and no commit log among the files. The document is to state that limit.'],
'd:B:1':['Tisch B fasst vier Beschlüsse, alle einstimmig, darunter die Aufteilung des Lesens und eine Tabelle der offenen Entscheidungen.','Table B takes four decisions, all unanimous, among them the split of the reading and one table of open decisions.'],
'v:B1':['Beide Tische beginnen ihr Dokument: elf Abschnitte, zunächst nur mit der Absicht, was sie sagen sollen.','Both tables begin their document: eleven sections, at first only stating what each is to say.'],
's:sad908a32':['M1 will an Tisch A die Prüfsummen nachrechnen. Das Skript scheitert: Die Sandbox kennt keinen TextEncoder. Das Skript von M2 an Tisch B scheitert gleich darauf ebenso.','At table A, M1 wants to recompute the digests. The script fails: the sandbox has no TextEncoder. M2’s script at table B fails the same way right after.'],
's:sc6d61f18':['Der zweite Versuch an Tisch A gelingt: Die Prüfsumme der Methodendatei beginnt mit ec929fbda170, der Digest des Evaluators ist 3b2e054370fe. Beide sind wie verlangt.','The second attempt at table A succeeds: the method file’s digest begins ec929fbda170, the evaluator digest is 3b2e054370fe. Both are as required.'],
'v:B3':['M1 schreibt an Tisch B den Abschnitt zu den Tests und Schwellen: decide.py setze die Entscheidungsregel der Präregistrierung ohne Abweichung um. Kein blockierender Befund.','At table B, M1 writes the section on the tests and gates: decide.py implements the preregistration’s decision rule without divergence. No blocking finding.'],
's:s49c64c7f':['Auch Tisch B rechnet nach, mit einem Skript von M2: Die Werte stimmen, auch für drei der Dateien, die seit dem ASSENT der Methode unverändert sein sollen.','Table B recomputes too, with a script by M2: the values match, also for three of the files that are to be unchanged since the method’s ASSENT.'],
'v:B4':['M3 schreibt „The preregistration“: die fünf Entscheidungen des Eigentümers, jede mit einer Empfehlung für die Zeit vor der Unterschrift.','M3 writes “The preregistration”: the owner’s five decisions, each with a recommendation for the time before the signature.'],
'v:B5':['M2 schreibt an Tisch B, was sich an der eingefrorenen Methode zeigen lässt. Die Geschichte der übrigen Pfade kann der Raum nicht prüfen: Der Eigentümer soll bestätigen, dass die Differenz leer ist.','At table B, M2 writes what can be shown about the frozen method. The room cannot check the history of the remaining paths: the owner is to confirm that the diff is empty.'],
'v:B6':['M3 schreibt „Arm A“: Die Reihenfolge und die Eingabe sind wie verlangt. Kein blockierender Befund.','M3 writes “Arm A”: the order and the input are as required. No blocking finding.'],
'v:B7':['M1 schreibt „Arm B and the cost ledger“ und findet zwei Punkte. R-B1: Unter den gelesenen Dateien ist keine mit den Einstellungen von Arm B für Phase 2. R-B2: Arm B hält nur den eigenen Lauf unter seiner Grenze; wer die Ausgaben von B und C zusammen gegen 60 € prüft, ist nicht benannt.','M1 writes “Arm B and the cost ledger” and finds two items. R-B1: none of the files read holds the settings of arm B for Phase 2. R-B2: arm B keeps only its own run under its cap; what checks the spend of B and C together against €60 is not named.'],
'v:A4':['An Tisch A schreibt M1 allein. Sein Abschnitt zur Präregistrierung nennt zwei Befunde blockierend und einen dritten unter Vorbehalt. Einer davon: Ein Satz lässt einen gescheiterten Batch anders ersetzen als Entscheidung 5.','At table A, M1 writes alone. Its section on the preregistration calls two findings blocking and a third conditionally. One of them: one sentence has a failed batch replaced in another way than decision 5 does.'],
'v:B8':['M3 schreibt „The blinding of the arms“: Der Test der Importe ist beschrieben, sein Ergebnis nicht belegt. Vor der Unterschrift soll die Spur der Importe festgehalten werden. Es fehle eine Prüfung, ein Hinweis auf gelesene versiegelte Daten sei das nicht.','M3 writes “The blinding of the arms”: the import test is described, its result not on record. Before the signature the import trace is to be recorded. A verification is missing; this is not a sign that sealed data were read.'],
'v:B9':['M2 schreibt „The draw of the batches“: Die Ziehung erfüllt jede Anforderung des Auftrags. Kein blockierender Befund.','M2 writes “The draw of the batches”: the draw satisfies every requirement of the brief. No blocking finding.'],
'v:B10':['M1 sammelt an Tisch B die Befunde, die nicht blockieren, darunter N-B2: Arm B warnt bei der Anmeldung über ein Abonnement nur, obwohl Entscheidung 2 den API-Schlüssel festlegt.','At table B, M1 gathers the findings that do not block, among them N-B2: arm B only warns about a subscription’s sign-in, although decision 2 fixes the API key.'],
'v:A5':['Tisch A, derselbe Gegenstand wie Fassung 3 von Tisch B: M1 nennt hier einen Befund blockierend. Hat B bestanden und wird C an der Obergrenze gestoppt, hat die Entscheidungsfolge kein festgelegtes Ergebnis.','Table A, the same subject as version 3 of table B: here M1 calls one finding blocking. If B has passed and C is stopped at the cap, the decision sequence has no defined outcome.'],
'v:B11':['M2 schreibt „Arm C“: Neuordnen, Prüfen und Rückfall sind wie verlangt umgesetzt. R-B2 bleibt offen und geht an das Urteil.','M2 writes “Arm C”: reranking, verification and fallback are implemented as specified. R-B2 stays open and goes to the verdict.'],
'L2':['Tisch B hat sein Budget verbraucht: 457.851 Tokens. Zehn von elf Abschnitten sind geschrieben. Es fehlt der elfte: das Urteil.','Table B has used up its budget: 457,851 tokens. Ten of eleven sections are written. The eleventh is missing: the verdict.'],
'v:A8':['Tisch A kommt noch bis „Arm B and the cost ledger“.','Table A still gets as far as “Arm B and the cost ledger”.'],
'L3':['Dann ist auch das Budget von Tisch A verbraucht: 467.082 Tokens. M1 hat sieben von elf Abschnitten des ersten Entwurfs geschrieben.','Then the budget of table A is used up as well: 467,082 tokens. M1 has written seven of eleven sections of the first draft.'],
'L7':['Der Lauf endet am Budget: 924.933 Tokens, 4,91 $. Kein Tisch hat abgestimmt, es gibt keinen Vergleich und kein Ergebnis.','The run ends on the budget: 924,933 tokens, $4.91. Neither table has balloted, there is no comparison and no result.'],
'end':['Die neueste Fassung von Tisch B, Fassung 11: Der Abschnitt „Verdict“ enthält nur, was er sagen soll. Dieser Lauf gibt kein ASSENT.','The newest version of table B, version 11: the section “Verdict” holds only what it is to say. This run gives no ASSENT.'],
'K1':['Was der Raum nicht prüfen konnte, prüft der Eigentümer an seinem Checkout: Die eingefrorenen Pfade sind seit dem ASSENT der Methode unverändert.','What the room could not check, the owner checks on his checkout: the frozen paths are unchanged since the method’s ASSENT.'],
'K2':['Drei Punkte werden im Repository umgesetzt: R-B1, R-B2 und, obwohl nicht blockierend, N-B2. Die übrigen nicht blockierenden Befunde bleiben, wie das Dokument sie führt.','Three items are carried out in the repository: R-B1, R-B2 and, although it does not block, N-B2. The other non-blocking findings stay as the document lists them.'],
'K3':['Ein zweiter, kürzerer Lauf am Commit mit diesen Änderungen soll sie prüfen und das Urteil schreiben.','A second, shorter run at the commit with these changes is to check them and write the verdict.'],
'sum':['Der erste Lauf auf einen Blick. Ein Klick auf eine Uhrzeit springt an die Stelle.','The first run at a glance. Click a time to jump there.'],
};
// The two-minute cut (#cut): key -> seconds; CUTCAP replaces captions that lean on skipped scenes.
const CUT = { L0: 9, L1: 7, 'm:1b55': 6, 's:sc6d61f18': 8, 'v:B3': 8, 'v:B5': 9, 'v:B7': 11, 'v:A5': 10, L2: 8, L3: 7, L7: 8, K1: 7, K2: 8, K3: 6, sum: 0 };
CUT.sum = 120 - Object.values(CUT).reduce((a, b) => a + b);
const CUTCAP = {
'm:1b55':['Eine Frage stellt sich an beiden Tischen gleich zu Beginn: Kann die Sandbox die Git-Geschichte lesen oder nur den Stand der Dateien?','One question comes up at both tables right at the start: can the sandbox read the git history, or only the tree?'],
's:sc6d61f18':['Die Prüfsummen lassen sich nachrechnen: Die der Methodendatei beginnt mit ec929fbda170, der Digest des Evaluators ist 3b2e054370fe. Beide sind wie verlangt.','The digests can be recomputed: the method file’s begins ec929fbda170, the evaluator digest is 3b2e054370fe. Both are as required.'],
'v:B5':['Die Git-Geschichte kann der Raum nicht lesen. Für die übrigen eingefrorenen Pfade soll der Eigentümer bestätigen, dass die Differenz leer ist.','The room cannot read the git history. For the remaining frozen paths the owner is to confirm that the diff is empty.'],
'v:A5':['Tisch A nennt bei decide.py einen Befund blockierend, Tisch B keinen: Hat B bestanden und wird C an der Obergrenze gestoppt, hat die Entscheidungsfolge kein festgelegtes Ergebnis.','On decide.py table A calls one finding blocking, table B none: if B has passed and C is stopped at the cap, the decision sequence has no defined outcome.'],
};
// Playing takes FIVE seconds in all: these scenes and every uncaptioned vote, answer, note and summary are passed over
// (their records still appear). The arrow keys reach each of them.
const FIVE = 300, PASS = ['m:3d39', 'm:9f92', 'm:c7d2', 'm:843e', 'm:e4f4', 'm:492e', 's:s618756a6', 'v:A2', 'v:A3', 'v:A6', 'v:A7', 'v:B2'];
const CH = [['Auftrag und Start','Task and start'],['Auftakt: Fragen und Vorschläge','Kickoff: questions and proposals'],['Abstimmen über die Regeln','Voting on the rules'],['Beide Tische schreiben','Both tables write'],['Das Budget ist verbraucht','The budget is used up'],['Nach dem Lauf','After the run']];
const SUM = [
['m:1b55','Der Raum kann die Git-Geschichte nicht lesen, nur den Stand der Dateien am Commit.','The room cannot read the git history, only the tree at the commit.'],
['s:sc6d61f18','Die Prüfsumme der Methodendatei und der Digest des Evaluators sind wie verlangt.','The method file’s digest and the evaluator digest are as required.'],
['v:B3','Tisch B findet in decide.py keinen blockierenden Befund.','Table B finds no blocking finding in decide.py.'],
['v:B7','R-B1 und R-B2: die Datei für Arm B in Phase 2 und die Prüfung der gemeinsamen Obergrenze.','R-B1 and R-B2: the run file of arm B for Phase 2 and the check of the joint cap.'],
['v:A5','Tisch A nennt in decide.py einen Befund blockierend.','Table A calls one finding in decide.py blocking.'],
['L2','Tisch B verbraucht sein Budget nach zehn von elf Abschnitten; das Urteil fehlt.','Table B uses up its budget after ten of eleven sections; the verdict is missing.'],
['L3','Tisch A verbraucht sein Budget nach sieben Abschnitten.','Table A uses up its budget after seven sections.'],
['L7','Der Lauf endet ohne Abstimmung, ohne Vergleich und ohne Ergebnis.','The run ends without a ballot, without a comparison and without a result.'],
['K2','R-B1, R-B2 und N-B2 werden umgesetzt; ein zweiter Lauf soll sie prüfen.','R-B1, R-B2 and N-B2 are carried out; a second run is to check them.']];
