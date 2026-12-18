// What differs from review to review, beside the captions
const R = {
  base: 'B', ver: 12, verdict: 's9', first: 'm:c8ae', ask: { q: 'm:ae11', a: 'm:57ec' }, drop: ['B:57ec'], // the person's answer is recorded at both tables, shown once
  view: { L2: 'B', L3: 'A', L4: 'B', L7: 'B', L8: 'B' }, plan: ['L3', 'L4', 'L5', 'L6', 'L7', 'L8'],
  look: { L2: 'bal', L3: 'chk', L6: 'doc' },
  chap: { 'm:c8ae': 1, 'm:83ac': 2, 'v:B1': 3, 'b:B:1:0': 4, 'v:A2': 5, L4: 6, L5: 7, 'm:57ec': 8 },
  spot: { 'v:B6': 'The command does not enforce', end: 'Blocking items' }, slow: ['v:B10', 'v:A10'],
  checks: [['B', 12, 'b:B:1:0', 1], ['A', 10, 'L3', 0]], // table, version, from which event on, passed
};
// Captions per recorded event: [de, en]. Every statement is taken from the room's record (export.json).
const CAP = {
'L0':['Der Auftrag: Darf kepler-5 eingefroren und sein versiegelter Split einmal geöffnet werden? Erlaubt sind nur zwei Antworten: ASSENT oder REQUIRED CHANGES.','The task: may kepler-5 be frozen and its sealed split opened once? Only two answers are allowed: ASSENT or REQUIRED CHANGES.'],
'L1':['Der Lauf startet an zwei Tischen zugleich. Tisch A: die Modelle schreiben reihum. Tisch B: alle schreiben. Budget: 1.500.000 Tokens.','The run starts at two tables at once. Table A: the models take turns. Table B: all write. Budget: 1,500,000 tokens.'],
'm:c8ae':['Auftakt an Tisch A: Jedes Modell sagt zuerst, wie es den Auftrag versteht, und macht dann Vorschläge.','Kickoff at table A: each model first says how it understands the brief, then makes proposals.'],
'm:3681':['M3 fragt, ob es kepler-6 schon gibt und wie sich das mit dem Einfrieren von kepler-5 verträgt.','M3 asks whether kepler-6 already exists and how that fits with freezing kepler-5.'],
'm:ae11':['M3 fragt den Menschen: Blockiert es, dass hier keine GPU läuft? Die Antwort kommt erst um 21:06:34, nach dem Ende des Laufs.','M3 asks the person: does it block that no GPU runs here? The answer only comes at 21:06:34, after the run has ended.'],
'm:f126':['Auftakt an Tisch B, zehn Sekunden später und unabhängig von Tisch A.','Kickoff at table B, ten seconds later and independent of table A.'],
'm:c737':['M3 will dem gekürzten Hash im Auftrag nicht trauen und ihn per Skript selbst nachrechnen.','M3 does not want to trust the truncated hash in the brief and proposes computing it with a script.'],
'm:f649':['Weichenstellung an Tisch A: M1 schlägt vor, dass nur nachgewiesene Fehler ein ASSENT blockieren.','A turning point at table A: M1 proposes that only actual defects block ASSENT.'],
'm:a839':['Erster konkreter Fund: Der Docstring nennt höchstens 15 h, der Code rechnet mit 30 h. Später als nicht blockierend eingestuft.','First concrete finding: the docstring says at most 15 h, the code uses 30 h. Later rated non-blocking.'],
'm:41a6':['Dieselbe Frage an Tisch B, aber offen gestellt: Was genau darf blockieren?','The same question at table B, but asked openly: what exactly may block?'],
'm:0d0a':['M2 widerspricht an Tisch A: Auch fehlende Belege für eine Pflichtprüfung müssen blockieren. M2 wird hier 2 zu 1 überstimmt.','M2 disagrees at table A: missing evidence for a mandatory check must block too. M2 is outvoted 2 to 1 here.'],
'm:799b':['An Tisch B gibt M2 dieselbe Antwort, und niemand widerspricht. Punkt 11 des späteren Verdikts beruft sich auf genau diesen Thread.','At table B, M2 gives the same answer and nobody objects. Item 11 of the later verdict cites exactly this thread.'],
'd:B:1':['Tisch B hat sechs Beschlüsse, alle einstimmig: Arbeitsteilung, Aufbau, Hashes selbst nachrechnen, „gelesen“ von „ausgeführt“ trennen.','Table B has six decisions, all unanimous: division of work, structure, recompute the hashes, keep “inspected” apart from “executed”.'],
'd:A:1':['Tisch A verbucht seine sechs Beschlüsse erst jetzt; die Stimmen lagen schon um 20:52:06 vor. Die Messlatte (#f649) gilt gegen die Stimme von M2.','Table A records its six decisions only now; the votes were in by 20:52:06. The bar (#f649) stands against the vote of M2.'],
'v:B1':['Tisch B beginnt das Dokument: neun Abschnitte, zunächst nur mit der Absicht, was sie sagen sollen.','Table B begins the document: nine sections, at first only stating what each is to say.'],
's:s914017bb':['M2 rechnet den SHA-256 der Methodendatei nach: Er stimmt mit der Präregistrierung überein.','M2 recomputes the SHA-256 of the method file: it matches the preregistration.'],
'v:B4':['M3 schreibt den Analyse-Abschnitt und listet offen auf, was nicht gelesen wurde: CUDA-Kernel, Astropy-Adapter, mehrere Stufen.','M3 writes the analysis section and openly lists what was not read: CUDA kernel, Astropy adapter, several stages.'],
's:s58c61085':['Ein Skript scheitert: TextEncoder gibt es in der Sandbox nicht.','A script fails: the sandbox has no TextEncoder.'],
'v:B6':['Der entscheidende Fund von M2: Die Sperre verlangt zwar zwei Nachweise, vergleicht den Commit aber nicht mit dem laufenden Build und erzwingt keine einmalige Öffnung.','The decisive finding by M2: the guard requires two records, but never compares the commit with the running build and does not enforce a single opening.'],
's:s80dd56cd':['Zweiter Versuch von M3: Methoden-Hash und Evaluator-Digest (6bc46423f52a) sind nachgerechnet.','Second attempt by M3: the method hash and the evaluator digest (6bc46423f52a) are recomputed.'],
'v:B8':['M3 vergleicht die Präregistrierung mit dem Evaluator und findet Stellen, an denen der Text nicht sagt, was der Code rechnet.','M3 checks the preregistration against the evaluator and finds places where the text does not say what the code computes.'],
'v:B9':['M1 prüft die Tests: kepler-5 fehlt in der Golden-Fixture, und der CUDA-Test lädt kepler-6.','M1 checks the tests: kepler-5 is missing from the golden fixture, and the CUDA test loads kepler-6.'],
'v:B10':['M3 schreibt das Verdikt von Tisch B: REQUIRED CHANGES, mit zwölf blockierenden Punkten.','M3 writes the verdict of table B: REQUIRED CHANGES, with twelve blocking items.'],
'v:B11':['Fassung 11: M3 überarbeitet den Analyse-Abschnitt und schreibt vor allem die Dateipfade aus.','Version 11: M3 revises the analysis section, mainly spelling out the file paths.'],
'v:B12':['Fassung 12: Das Verdikt wird sprachlich geschärft, das Urteil bleibt gleich. Das ist die Fassung, die am Ende gilt.','Version 12: the wording of the verdict is tightened, the judgement stays. This is the version that stands in the end.'],
'b:B:1:0':['Abstimmung, Runde 1: M3 lehnt das selbst geschriebene Verdikt ab. Punkt 12 sei veraltet, weil ein anderer Abschnitt die Antwort schon enthält.','Ballots, round 1: M3 rejects the verdict it wrote itself. Item 12 is stale because another section already holds the answer.'],
'b:B:1:1':['M1 lehnt aus demselben Grund ab: Abschnitte widersprechen einander. Das Urteil REQUIRED CHANGES bestreitet M1 nicht.','M1 rejects for the same reason: sections contradict each other. M1 does not dispute REQUIRED CHANGES itself.'],
'b:B:1:2':['M2 lehnt ebenfalls ab: Kernel, Astropy-Adapter und mehrere Stufen sind noch ungelesen. Runde 1 endet 0 von 3.','M2 rejects too: kernel, Astropy adapter and several stages are still unread. Round 1 ends 0 of 3.'],
'b:B:2:0':['Runde 2 über dieselbe Fassung 12: M1 lehnt wieder ab, eine Überarbeitung gab es nicht.','Round 2 on the same version 12: M1 rejects again; there was no revision in between.'],
'b:B:2:1':['M2 bringt drei weitere Einwände ein, darunter: Die Sperre müsse auch prüfen, ob es der richtige Split ist.','M2 raises three more objections, among them: the guard must also check that it is the right split.'],
'b:B:2:2':['M3 lehnt ab, nennt aber genau die Änderungen, mit denen es zustimmen würde. Runde 2: wieder 0 von 3.','M3 rejects, but names the exact edits with which it would approve. Round 2: again 0 of 3.'],
'L2':['Tisch B endet ohne Einigung: Das Budget ist verbraucht. Gestritten wurde über Lücken im Dokument, nicht über das Urteil.','Table B ends without agreement: the budget is used up. The dispute was about gaps in the document, not about the judgement.'],
'v:A2':['Zurück zu Tisch A: Hier schreibt M1 alle neun Abschnitte allein.','Back to table A: here M1 writes all nine sections alone.'],
's:sd94af59d':['Auch M1 stolpert über den fehlenden TextEncoder.','M1 trips over the missing TextEncoder as well.'],
's:s8466554e':['M1 hasht alle sieben Methodendateien, kepler-0 bis kepler-6. Diese Tabelle wird später von Tisch B übernommen.','M1 hashes all seven method files, kepler-0 to kepler-6. Table B later takes this table over.'],
'v:A4':['Anders als Tisch B geht Tisch A den ganzen Analyse-Worker samt CUDA-Kernel durch. M3 wird später bezweifeln, wie tief.','Unlike table B, table A goes through the whole analysis worker including the CUDA kernel. M3 will later doubt how deeply.'],
'v:A6':['Tisch A liest dieselbe Sperre, findet aber nichts Blockierendes: Beide Nachweise werden verlangt, das Commit-Feld muss nur gefüllt sein.','Table A reads the same guard but finds nothing blocking: both records are required, the commit field only has to be non-empty.'],
's:seb44cf3c':['Evaluator-Digest und Hash der Präregistrierung sind nachgerechnet. Der Digest ist derselbe wie an Tisch B.','Evaluator digest and preregistration hash are recomputed. The digest is the same as at table B.'],
'v:A10':['Das Verdikt von Tisch A: ASSENT. Kein Fund erreiche die Messlatte, die der Tisch zu Beginn beschlossen hat.','The verdict of table A: ASSENT. No finding is said to meet the bar the table had set at the start.'],
'L3':['Tisch A scheitert an der automatischen Prüfung: Ein genannter Pfad steht nicht in den Quellen. Deshalb wird hier nie abgestimmt.','Table A fails the automatic check: a path it names is not in the sources. So no ballots are ever held here.'],
'L4':['Zwei Dokumente, zwei gegensätzliche Urteile. Jetzt vergleichen alle drei Modelle sie blind, ohne zu wissen, welcher Tisch welches schrieb.','Two documents, two opposite judgements. Now all three models compare them blind, without knowing which table wrote which.'],
'c:0':['M2 bevorzugt B: REQUIRED CHANGES folge aus den Funden, während A zustimme und wesentliche Prüfungen dem Betreiber überlasse.','M2 prefers B: REQUIRED CHANGES follows from its findings, while A assents and leaves material checks to the operator.'],
'c:1':['M3 bevorzugt B: Das ASSENT von A stütze sich auf eine Sperre, die die einmalige Öffnung gar nicht erzwingt.','M3 prefers B: the ASSENT of A rests on a guard that does not enforce the single opening.'],
'c:2':['M1, das A geschrieben hat, bevorzugt A: vollständiger gelesen, in sich stimmig. Bei Präregistrierung und Sperre sieht auch M1 Tisch B vorn.','M1, which wrote A, prefers A: read more completely, consistent in itself. On the preregistration and the guard, even M1 sees B ahead.'],
'L5':['2 zu 1 für Tisch B: Sein Dokument wird die Basis. Drei Punkte aus A gehen in die gemeinsame Schlussrunde.','2 to 1 for table B: its document becomes the base. Three points from A go to the joint final round.'],
'm:17d0':['M2 widerspricht der Hash-Tabelle: Sie beweise nicht, dass die Dateien unverändert blieben. 2 von 3 genügen trotzdem.','M2 disagrees on the hash table: it does not prove that the files stayed unchanged. 2 of 3 is enough anyway.'],
'd:B:2':['Alle drei Übernahmen sind beschlossen und werden zu Arbeitsaufträgen an drei Abschnitte.','All three take-overs are decided and become work orders for three sections.'],
's:sc8518ff6':['M3 scheitert noch einmal am TextEncoder.','M3 fails on the TextEncoder once more.'],
's:s0ea6bb7a':['Im zweiten Anlauf bestätigt M3 den Hash der Präregistrierung: 238a626b…','At the second attempt M3 confirms the preregistration hash: 238a626b…'],
'v:B13':['Fassung 13 übernimmt nur einen der drei Punkte: die Hash-Tabelle. Analyse und Verdikt bleiben unverändert.','Version 13 takes over only one of the three points: the hash table. Analysis and verdict stay unchanged.'],
'L6':['Dann ist auch das Budget der Schlussrunde verbraucht.','Then the budget of the final round is used up as well.'],
'L7':['Fassung 13 wurde nicht angenommen, also bleibt die Basis: Tisch B, Fassung 12. Insgesamt 1.551.590 Tokens, 6,90 $.','Version 13 was not accepted, so the base stays: table B, version 12. In all 1,551,590 tokens, $6.90.'],
'm:57ec':['Der Eigentümer beantwortet die CUDA-Frage: kein Blocker, der GPU-Lauf ist außerhalb belegt. In Fassung 12 floss das nicht mehr ein.','The owner answers the CUDA question: not a blocker, the GPU run is evidenced outside. It no longer went into version 12.'],
'L8':['21:22:08: jea nimmt Fassung 12 an. Das hält das Ergebnis der Prüfung fest. Eine Freigabe ist es nicht.','21:22:08: jea accepts version 12. This records the result of the review. It is not a release.'],
'end':['Das Ergebnis: REQUIRED CHANGES. Punkte 1 bis 8 betreffen Sperre und Präregistrierung, 9 bis 12 CUDA-Nachweise, ungelesene Dateien und Tests. Der Split bleibt zu.','The result: REQUIRED CHANGES. Items 1 to 8 concern the guard and the preregistration, 9 to 12 CUDA evidence, unread files and tests. The split stays closed.'],
'sum':['Der Weg zum Verdikt auf einen Blick. Ein Klick auf eine Uhrzeit springt an die Stelle.','The way to the verdict at a glance. Click a time to jump there.'],
};
// The two-minute cut (#cut): key -> seconds; CUTCAP replaces captions that lean on skipped scenes.
const CUT = { L0: 7, L1: 6, 'm:f649': 6, 'm:0d0a': 6.5, 'm:799b': 7, 'v:B6': 9, 'v:B10': 7, L2: 8, 'v:A10': 7, L3: 6.5, L4: 6, 'c:1': 6, L5: 6.5, L7: 6, L8: 6, end: 7, sum: 0 };
CUT.sum = 120 - Object.values(CUT).reduce((a, b) => a + b);
const CUTCAP = {
'L2':['Tisch B lehnt das eigene Dokument in zwei Runden 0 von 3 ab, dann ist das Budget verbraucht. Gestritten wurde über Lücken, nicht über das Urteil.','Table B rejects its own document 0 of 3 in two rounds, then the budget is used up. The dispute was about gaps, not about the judgement.'],
'v:A10':['Tisch A kommt zum gegenteiligen Verdikt: ASSENT. Kein Fund erreiche die Messlatte, die der Tisch zu Beginn beschlossen hat.','Table A reaches the opposite verdict: ASSENT. No finding is said to meet the bar the table had set at the start.'],
'L7':['Die Schlussrunde bringt keine angenommene Fassung. Also bleibt die Basis: Tisch B, Fassung 12.','The final round yields no accepted version. So the base stays: table B, version 12.'],
};
// Playing takes FIVE seconds in all: these scenes and every uncaptioned vote, answer, note and summary are passed over
// (their records still appear). The arrow keys reach each of them.
const FIVE = 300, PASS = ['m:3681', 'm:f126', 'm:c737', 's:s58c61085', 's:sd94af59d', 's:sc8518ff6', 's:s0ea6bb7a', 's:s80dd56cd', 'v:B11', 'v:A4', 'b:B:1:1', 'b:B:2:0', 'L6', 'd:B:2'];
const CH = [['Auftrag und Start','Task and start'],['Auftakt: Fragen und Vorschläge','Kickoff: questions and proposals'],['Abstimmen über die Regeln','Voting on the rules'],['Tisch B schreibt','Table B writes'],['Tisch B stimmt ab','Table B ballots'],['Tisch A schreibt','Table A writes'],['Blindvergleich','Blind comparison'],['Gemeinsame Schlussrunde','Joint final round'],['Der Mensch entscheidet','The person decides']];
const SUM = [
['m:0d0a','An Tisch A wird M2 überstimmt: Die Messlatte nennt nur nachgewiesene Fehler, fehlende Belege stehen nicht darin.','At table A, M2 is outvoted: the bar lists only actual defects, missing evidence is not in it.'],
['m:799b','Tisch B lässt die Gegenposition stehen: Auch fehlende Belege blockieren.','Table B lets the opposite stand: missing evidence blocks too.'],
['v:B6','Tisch B findet die Lücken in der Sperre: kein Abgleich mit dem Build, keine erzwungene einmalige Öffnung.','Table B finds the gaps in the guard: no comparison with the build, no enforced single opening.'],
['v:B10','Tisch B urteilt REQUIRED CHANGES, wird sich über das Dokument aber nicht einig (zweimal 0 von 3).','Table B rules REQUIRED CHANGES, but does not agree on the document (0 of 3, twice).'],
['v:A10','Tisch A urteilt ASSENT, besteht aber die automatische Prüfung nicht.','Table A rules ASSENT, but does not pass the automatic check.'],
['L5','Im Blindvergleich bevorzugen 2 von 3 Modellen das Dokument von Tisch B.','In the blind comparison, 2 of 3 models prefer the document of table B.'],
['L7','Die Schlussrunde bringt keine angenommene Fassung, es bleibt bei Fassung 12.','The final round yields no accepted version, so version 12 stays.'],
['L8','jea nimmt Fassung 12 an: REQUIRED CHANGES, der Split bleibt versiegelt.','jea accepts version 12: REQUIRED CHANGES, the split stays sealed.']];
