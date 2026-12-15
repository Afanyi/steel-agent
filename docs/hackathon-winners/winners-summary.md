# Gewinnerprojekte der Microscopy Hackathons 2024 und 2025: Was sie abgegeben haben

> Zweck: Vorlage für unsere eigene Abgabe (Challenge 1.21, Hackathon 3, 15.–17.12.2026).
> Recherchiert am 15.12.2026 auf den Hackathon-Seiten, in den Gewinner-Repos und in den eingereichten Dokumenten.
> Bilder liegen in `img/`. Es sind Screenshots der öffentlichen Seiten bzw. Dokumente der jeweiligen Teams.

---

## 1. Überblick

| Jahr | Platz | Projekt | Gebiet | Methode | Abgabe |
|---|---|---|---|---|---|
| 2024 | 1. | **GANder**: ferroelastisch–ferroelektrische Domänen per Image-to-Image-Translation | PFM / AFM | pix2pix-GAN | GitHub + PDF (3 S.) + readme |
| 2024 | 2. | **AutoScriptCopilot** | TEM-Steuerung | LLM/VLM-Agent als State Machine | GitHub + PDF + readme |
| 2024 | 3. | **Structure Discovery** (Image-to-Graph) | nc-AFM | Relationformer (Transformer) | GitHub + PDF + readme |
| 2025 | Overall Winner ($7k) | **H-051**: Interpretable Digital Twins for STEM Aberration Correction | STEM | LLM-Log-Parsing + SINDy + Simulator + PPO-RL | Code + Video + Doc (5 S.) |
| 2025 | 2nd Overall ($3k) | **H-065**: Autonome Identifikation von Metall-Mikrostrukturen | EBSD | VAE-Latent-Space + Mahalanobis + Quadtree | Code + Video + 2-Seiten-PDF |
| 2025 | 2nd Place (Covalent, $3k) | **H-068**: TwinSpec, Digital Twin für GIWAXS | Röntgenstreuung | Lakehouse + Web-Konsole + Unity + PCA | 6 Repos + Website + Video + Doc |
| 2025 | 3rd Place (Covalent, $2k) | **H-064**: RONIN, Aberrationen aus Ronchigrammen | STEM | ResNet-18-Regression auf synthetischen Daten | Code (2 Notebooks) + Video + Doc |

**Hinweis zur Rangfolge 2025:** 2025 gab es keine einfache Platzierung 1–3. Die Hauptpreise teilten sich zwei Sponsoren: Renaissance Philanthropy vergab Overall und 2nd Overall, Covalent vergab 2nd und 3rd Place. Deshalb sind hier vier Projekte aufgeführt.

![Awards 2025](img/2025_awards_table.jpg)
*Awards-Seite 2025 (kaliningroup.github.io/mic_hackathon_2/awards)*

![Gewinner 2024](img/2024_winners_table.jpg)
*Gewinnertabelle 2024 (kaliningroup.github.io/mic-hackathon)*

---

## 2. Das Abgabeformat

| | 2024 | 2025 |
|---|---|---|
| **Code** | GitHub-Repo | GitHub-Repo (bei einem Team Box) |
| **Dokument** | PDF im Google-Drive-Ordner, plus `readme.md` mit den Links | Google Doc oder PDF, meist **ca. 2 Seiten** als Kurzpaper |
| **Video** | nicht verpflichtend sichtbar | **Pflicht:** ein Link pro Projekt (YouTube, Drive oder Box) |
| **Einreichung** | Drive-Ordner pro Team (`team5`, `team13`, …) | Tabelle mit ID (H-001 …), Code / Video / Doc |

Aus der FAQ (gilt 2025 und 2026): **Alle eingereichten Daten, der Code und die Ergebnisse müssen vollständig offen sein.** Nach dem Hackathon schreiben die Organisatoren mit den Teams ein gemeinsames Paper.

→ Für uns heißt das: ein **öffentliches GitHub-Repo**, ein **Kurzpaper von ca. 2 Seiten** (Abstract, Methode, Ergebnisse mit Abbildungen, Referenzen) und ein **Video von 2–3 Minuten**.

---

## 3. Die Projekte im Detail

### 2024, Platz 1: GANder (Ferroelastic–Ferroelectric Domains Observed by Image-to-Image Translation)

**Team:** 3 Personen (Uni Genf, JLU Gießen, DTU).
**Links:** [Code](https://github.com/yssion/mic-hackathon-GANder) · [Drive](https://drive.google.com/drive/folders/120aacIo92APMLo__jbaIO9FT1D_hqKcT)

**Idee:** Aus einem AFM-Höhenbild (Topographie) wird das PFM-Amplitudenbild vorhergesagt. Damit lässt sich die ferroelektrische Polarisation ohne Spannung und ohne Kontakt mit der Spitze abschätzen.

**Methode:**
- pix2pix-GAN; Höhen- und Amplitudenkanal als Bildpaar (je 256×256, zusammen 512×256)
- Nur **78 PFM-Bilder**, augmentiert durch Rotation (±20°), Zufallsausschnitte, Jitter und Spiegelung
- 40 000 Trainingsschritte, ca. 3,5 h

**Was hochgeladen wurde:**
- Repo mit nur **10 Dateien**: 4 Notebooks in fester Reihenfolge (Konvertierung → Augmentation → Training → Test), eine Beispieldatei `.ibw`, Lizenz, README
- README im Stil eines Papers: Hintergrund, Modell, Code (Ausführungsreihenfolge), **Ergebnisse mit gutem *und* schlechtem Beispiel**, Fazit und Ausblick, Methoden, Referenzen
- Das trainierte Modell extern verlinkt (Uni-Server)
- PDF (3 Seiten) mit demselben Inhalt

![GANder PDF](img/2024_GANder_pdf_page1.jpg)
*Erste Seite des GANder-PDFs: Titel, Autoren, Hintergrund, Ergebnisse*

**Was gut war:**
- **Ehrliche Fehleranalyse:** Fig. 2 zeigt ausdrücklich ein „less ideal example“ und erklärt es mit möglichem Overfitting, weil Trainings- und Testbilder ähnliche Regionen zeigen. Das ist genau unser Leakage-Thema.
- Die physikalische Interpretation des Ergebnisses: Das Modell lernt a-Domänen, aber nicht die rein ferroelektrische c-Domänen-Umkehr.
- Ein kleiner, klarer Umfang, und alles ist reproduzierbar.

---

### 2024, Platz 2: AutoScriptCopilot

**Team:** 4 Personen (Argonne, USC).
**Links:** [Code](https://github.com/xyin-anl/AutoScriptCopilot) · [Drive](https://drive.google.com/drive/folders/123BAAJnAccojaPxiTgR-xil1Z8ZebpAZ)

**Idee:** Ein State-Machine-Workflow steuert TEM-Experimente automatisch über die Thermo-Fisher-API AutoScript. Ein LLM empfiehlt Parameter, ein VLM bewertet die Bildqualität.

**Methode:**
- Framework `nodeology` (LangGraph-artig); ein typisierter Zustand `TEMState` enthält Mikroskopstatus, Optik, Aufnahmeparameter, Wissensbasis und Ergebnisse
- Knoten: `validate_setup` → `parameter_recommender` (LLM) → `acquire_image` → `quality_assessor` (VLM) → `parameter_optimizer` → `data_analysis`
- Human-in-the-Loop an kritischen Punkten

**Was hochgeladen wurde:**
- Repo mit **7 Dateien**: Workflow, Mikroskop-Manager, **Mock-TEM-Client** (Test ohne Hardware), `requirements.txt` und `tem_workflow.yaml` (exportierbares Workflow-Template)
- Die README erklärt **warum** (Why State Machines? Why Nodeology? Why AutoScript?) und beschreibt Design, Zustand, Knoten, Nutzung und Best Practices
- Workflow-Diagramm (Mermaid-PNG)
- `project_description.pdf` + readme

**Was gut war:**
- **Agent-Architektur sauber begründet.** Das ist für unser B2/B3 direkt übertragbar.
- Ein **Mock-Client** macht das Projekt ohne Mikroskop testbar. Für uns entspricht das dem Sandbox- bzw. Trockenlauf-Modus.
- Expliziter Zustand plus Optimierungshistorie, also eine Art Logging-Vorbild.

---

### 2024, Platz 3: Structure Discovery through Image-to-Graph ML

**Team:** 3 Personen (Aalto University).
**Links:** [Code (Branch `afm-main`)](https://github.com/SINGROUP/relationformer-hack/tree/afm-main) · [Drive](https://drive.google.com/drive/folders/120Bf0Muow8Xu9F5NEhDh9H0TT6GdatZt)

**Idee:** Molekülstruktur, also Atome und Bindungen als Graph, direkt aus simulierten nc-AFM-Bildern vorhersagen. Ein End-to-End-Modell ersetzt die bisherige zweistufige Pipeline.

**Methode:** Relationformer (DETR-artiger Transformer, der Objekte und Relationen gleichzeitig vorhersagt), trainiert auf Daten aus dem Simulator PPAFM.

**Was hochgeladen wurde:**
- Fork des Relationformer-Codes (51 Dateien: Modelle, Losses, Metriken, Dataloader, Config, Slurm-Skript)
- README: Motivation, What we've done, Methods, **Expected results** (das Training war zum Ende noch nicht fertig!), 5 Referenzen
- PDF + readme

**Was gut war:**
- Klare Motivation und Einbettung in die eigene Vorarbeit (3 eigene Paper zitiert).
- **Auch ein unfertiges Ergebnis kann gewinnen**, wenn Problem, Ansatz und Plan überzeugen.

---

### 2025, Overall Winner: H-051, Interpretable Digital Twins for Autonomous STEM Aberration Correction

**Team:** 5 Personen (LBNL / NCEM, UC Berkeley, UCLA).
**Links:** [Code](https://github.com/tyh0123/RL_STEM/tree/main) · [Video](https://drive.google.com/file/d/1lzxbd0aL_5CqCrtRDdD9TwLgZKOKqD_y/view?usp=sharing) · [Doc](https://docs.google.com/document/d/1TWxLzRUCvqmXhM8edVJ1Mz4boBzygOwKR0qSr_yRvjM/edit?usp=sharing)
**Zusatz:** zusätzlich Compute-Credits im Wert von $5 000.

**Idee:** Die Aberrationskorrektur im STEM ist nichtlinear und stark gekoppelt: Korrigiert man einen Term, verstellt sich ein anderer. Die Pipeline lernt diese Kopplung aus echten Bediener-Logs und trainiert damit einen RL-Agenten.

**Methode (4 Bausteine):**
1. **LLM-Parsing:** Ein LLM wandelt unstrukturierte, echte Korrektur-Logs des TEAM-0.5-Mikroskops in strukturierte Zeitreihen um (Zustand → Aktion).
2. **Symbolische Regression (SINDy):** findet interpretierbare Gleichungen für die Kopplung, also wie eine Korrektur mehrere Aberrationen verändert.
3. **Digital Twin:** ein Simulator mit den gelernten Kopplungen, Rauschen und Stellgrenzen sowie einer GUI, die der echten Korrektor-Software nachempfunden ist.
4. **PPO-Reinforcement-Learning:** Der Agent gibt mehrdimensionale Korrekturbefehle aus. Die Belohnung ist schnelle Konvergenz, Instabilität wird bestraft, bei Überschreitung einer Sicherheitsgrenze gibt es einen Abbruch.

**Was hochgeladen wurde:**
- Doc (ca. 5 Seiten, „short paper“): Autoren mit Affiliationen, Abstract, nummerierte Methodik, **2 große Abbildungen** (Gesamtarchitektur und Ergebnis-Panels a/b/c), 4 Referenzen
- Repo (heute über 1 200 Dateien; es wurde **nach dem Hackathon stark weiterentwickelt**, inzwischen mit Multi-Agent-Orchestrator auf Claude-Basis, Mock-Modus, `skills/decision_rules.md`, das aus Logs lernt, und Regel-Compiler)
- Video

![H-051 Figure 1](img/2025_H051_figure1.jpg)
*H-051, Fig. 1: Architektur aus LLM-Agent → symbolische Regression → Digital Twin → RL, im geschlossenen Kreis mit dem echten Mikroskop*

**Was gut war:**
- **LLM nur dort, wo es sinnvoll ist** (Parsing unstrukturierter Logs), der Rest ist klassische, interpretierbare ML. Das passt genau zu unserer B3-Idee, LLMs nur für passende Aufgaben einzusetzen.
- **Eine Architekturabbildung erklärt das ganze Projekt** auf einen Blick.
- Ehrliche Grenzen: nur Aberrationen niedriger Ordnung, weil Logs höherer Ordnung selten sind.
- Echte Daten (Bediener-Logs) plus ein Simulator, auf dem der Agent sicher trainieren kann.

---

### 2025, 2nd Overall Winner: H-065, Autonomous Identification of Metal Microstructural Features (EBSD)

**Team:** 6 Personen (Mines ParisTech / PSL, UIUC).
**Links:** [Code (Box)](https://uofi.app.box.com/s/rqb0ojsxzx9tmwxwjgfetvl0hc64kqzz) · [Video (Box)](https://uofi.box.com/s/d59ph4gn4pbtgfrc6t6u864ftosgxyr1) · [2-Seiten-PDF (Box)](https://uofi.box.com/s/4v2jqxffobtf061kabl76qb13bik80pe)
**Zusatz:** gewann außerdem einen Sponsorpreis ($1 000 + Plattformzugang). **Am nächsten an unserem Thema**, denn es geht um Metall-Mikrostruktur.

**Idee:** Ein EBSD-Mikroskop findet Mikrostrukturmerkmale (Phasen, Körner, Versetzungszellen) selbstständig, ohne Vorwissen, und misst dabei möglichst wenige Punkte.

**Methode (3 Konzepte):**
1. Ein **VAE** kodiert Kikuchi-Beugungsmuster direkt in einen latenten Raum (z. B. 128-dimensional), ohne physikalische Nachverarbeitung. Dieser Teil stammt aus Vorarbeit der Gruppe.
2. **Mahalanobis-Distanz** im latenten Raum als Ähnlichkeitsmaß, ohne vom Nutzer gesetzte Schwellen, also vollständig unüberwacht.
3. Ein **Quadtree-Algorithmus** verfeinert das Messgitter adaptiv an den Grenzen zwischen Merkmalen.

**Was hochgeladen wurde:** ein 2-Seiten-PDF (Titel, Autoren, Introduction, Approach, „Three key concepts“, Next steps, Fußnote zur Vorarbeit) mit **einer großen Übersichtsabbildung** auf Seite 2; Code und Video auf Box.

![H-065 Seite 1](img/2025_H065_page1.jpg)
*H-065, Seite 1: Problem zuerst, wichtige Sätze fett hervorgehoben*

![H-065 Figure 1](img/2025_H065_figure1.jpg)
*H-065, Fig. 1: Workflow mit nummerierten Konzepten ①②③ und dem autonom erzeugten Mikrostrukturbild*

**Was gut war:**
- **Genau 2 Seiten**, sehr dicht. Die Kernaussagen sind **fett** gesetzt, sodass ein Juror sie in 30 Sekunden findet.
- **Die Nummern ①②③ im Text und in der Abbildung sind verknüpft**, was die Orientierung erleichtert.
- **Klar getrennt, was im Hackathon neu entstand und was aus Vorarbeit stammt** (Fußnote).
- „Next steps“ nennt offen, was fehlt: Die Mikroskop-API ist nicht angebunden, und ein Test am echten System steht aus.

---

### 2025, 2nd Place (Covalent): H-068, TwinSpec, Digital Twin für GIWAXS

**Team:** 1 Person (NC State).
**Links:** [Code (GitHub-Org mit 6 Repos)](https://github.com/twinspec) · [Website](https://www.twinspec.org) · [Video](https://youtu.be/tBsrDp0h4R4) · [Doc](https://docs.google.com/document/d/1MYFuEkLLAePVujy-lrl0OXEuzmurAOIS_aSf1YrQljM/edit?tab=t.0)

**Idee:** GIWAXS-Messungen gibt es fast nur am Synchrotron. TwinSpec macht aus Literaturdaten einen interaktiven Digital Twin, mit dem man Geometrie und Parameter ohne Strahlzeit erkunden kann.

**Methode / Architektur (modular, 6 Repos):** Lakehouse (Daten mit Herkunftsnachweis: PDFs → digitalisierte CSVs → Metadaten-JSON), ein Data Twin (deterministisch, binning und Normalisierung), eine Operator-Web-Konsole, ein Unity-3D-Twin der Geometrie, FeatureML (physikalisch motivierte Deskriptoren → PCA, 89 % Varianz in 2 Komponenten).

**Was hochgeladen wurde:** ein Doc mit Hintergrund, Architektur (je Komponente ein Unterabschnitt), Methodik, Ergebnissen und Ausblick, dazu eine Architekturabbildung, eine **Live-Website** und ein Video.

**Was gut war:**
- **Provenance-first:** Jeder Wert lässt sich bis zur Quelle zurückverfolgen. Das entspricht unserem Logging-Prinzip.
- **Transparenzerklärung:** Das Doc sagt offen, was vor dem Hackathon schon existierte und dass der Code **mit ChatGPT-Unterstützung** geschrieben wurde. Das wurde also nicht bestraft.
- Eine Einzelperson mit einer **interaktiven Live-Demo**, die sichtbar und anfassbar ist.

---

### 2025, 3rd Place (Covalent): H-064, RONIN (Ronchigram-based Optical Neural Inference)

**Team:** 3 Personen (ASU, UTK).
**Links:** [Code](https://github.com/msunda17/RONIN) · [Video](https://youtu.be/JG7722Slxbo) · [Doc](https://docs.google.com/document/d/1bHefdCF3I6p6G0BU7LfxV4ykWR20JqAiX8G8kZBXi5Y/edit)

**Idee:** Aberrationskoeffizienten direkt aus Ronchigramm-Bildern vorhersagen, als Regression von Bild zu Parametern.

**Methode:** Ein physikbasierter Generator erzeugt synthetische Ronchigramme (C10, C12, C21, C23, C30). Darauf läuft ein **ResNet-18 (vortrainiert auf ImageNet) mit Regressionskopf**, mit L1-Loss, LR-Scheduling und Daten, die während des Trainings erzeugt werden.

**Ergebnisse:** C12 (Astigmatismus) ca. 93 %, R² ≈ 0,91; C10 (Defokus) ca. 72 %. Bei Koma und dreizähligem Astigmatismus ist die Genauigkeit geringer, C30 ist kaum vorhersagbar. Das Team erklärt die Unterschiede physikalisch: Manche Aberrationen sind im Ronchigramm kaum sichtbar.

**Was hochgeladen wurde:** ein sehr kurzes Doc (ca. 450 Wörter: Abstract, Intro, Methodik, Ergebnisse als Stichpunkte, Fazit, 3 Referenzen); das Repo enthält **nur 2 Notebooks**, ohne README.

**Was gut war:**
- **Einfacher Ansatz, sauber ausgeführt:** Ein Standard-ResNet genügt, wenn die Frage klar ist.
- Die Ergebnisse sind **pro Klasse** aufgeschlüsselt, und die schwachen Klassen werden begründet statt versteckt.
- Zeigt aber auch, dass selbst minimale Repos ohne README gewinnen können. **Darauf sollten wir uns nicht verlassen:** Für Reproduzierbarkeit ist unser Anspruch höher.

---

## 4. Muster: Was die Gewinner gemeinsam haben

1. **Klares Problem aus der Praxis im ersten Absatz.** Etwa „langsam, abhängig vom Bediener, nicht reproduzierbar“ oder „Strahlzeit ist knapp“. Dazu ein messbares Ziel.
2. **Eine zentrale Architekturabbildung**, die das ganze Projekt erklärt (H-051, H-065, H-068, AutoScriptCopilot).
3. **Kurzpaper-Struktur:** Titel → Autoren mit Affiliationen → Abstract → Methode (nummeriert) → Ergebnisse mit Abbildungen → Grenzen / Next steps → Referenzen (3–5 reichen).
4. **Ehrlichkeit wird belohnt:** schlechte Beispiele zeigen (GANder), schwache Klassen erklären (RONIN), Grenzen benennen (H-051, H-065), Vorarbeit und KI-Hilfe offenlegen (H-065, H-068).
5. **Physikalische bzw. materialwissenschaftliche Interpretation** statt nur Zahlen: *warum* das Modell bei etwas versagt.
6. **Ohne Hardware testbar:** Mock-Client, Simulator oder Digital Twin (AutoScriptCopilot, H-051, H-064).
7. **Autonomie und Agenten liegen im Trend:** 2025 gewannen vor allem „autonomes Mikroskop“-Projekte. 2026 vergibt Anthropic eigens einen Preis für das *best agent-driven instrument project* (neben Overall Winner und Runner-up, jeweils Claude-API-Credits).
8. **Ein kleiner Umfang reicht:** Mehrere Gewinner haben nur 2–10 Code-Dateien. Entscheidend ist, dass die Geschichte schlüssig ist.

---

## 5. Was wir für Challenge 1.21 übernehmen

### Abgabe-Checkliste

- [ ] **Öffentliches GitHub-Repo** (Daten, Code und Ergebnisse müssen offen sein; Datensatz CC BY 4.0 mit Quellenangabe)
- [ ] **README im Paper-Stil** (Vorbild GANder): Hintergrund → Methode → So führt man es aus (Reihenfolge der Skripte) → Ergebnisse mit Bildern → Grenzen → Referenzen
- [ ] **Kurzpaper von ca. 2 Seiten** (Vorbild H-065): wichtige Sätze fett, eine große Abbildung, nummerierte Konzepte, „Next steps“
- [ ] **Video von 2–3 Minuten**, verlinkt in README und Kurzpaper
- [ ] **Abschnitt zur Transparenz:** Was existierte vorher (Datensatz, Baseline-Bibliothek), was ist neu, wo wurde KI beim Programmieren eingesetzt (besonders wichtig, weil B1 „ohne LLM“ sein soll)

### Abbildungen, die wir brauchen

1. **Architekturbild** des Agenten-Loops (Read → Plan → Try → Test → Learn), mit Sandbox, B2-/B3-LLM-Auswahl und markierten Logs, im Stil von H-051 Fig. 1
2. **Vergleich auf einem Bild:** Original | Ground Truth | B0 | bestes Modell | Fehlerkarte (wie in unserem Plan)
3. **Tabelle B0–B3:** mIoU, IoU pro Phase, Fehler des Martensitanteils (pp), Personenminuten, Rechenzeit, LLM-Kosten
4. **Ein gutes und ein schlechtes Beispiel** mit physikalischer Erklärung, z. B. „kleine Martensitinseln werden übersehen“ (GANder-Prinzip)
5. Optional: **Verlauf der Validierungsscores über die Versuche** für B1, B2 und B3, damit man sieht, wer wie schnell besser wird

### Inhaltliche Punkte, die die Jury wahrscheinlich schätzt

- **Einsatz der LLMs begründen** wie bei H-051 und B3: LLM nur für Literatur, Planung und Fehleranalyse; Metriken und Monitoring macht normaler Code.
- **Herkunft jeder Entscheidung:** Jede Änderung des Agenten ist mit Hypothese und Paper verknüpft (wie TwinSpecs provenance-first-Ansatz).
- **Leakage ansprechen:** GANder vermutete Overfitting wegen ähnlicher Regionen in Training und Test. Wir prüfen das aktiv.
- **Grenzen nennen:** ein Datensatz, ein Stahl (DP800), 171 Bildpaare aus einer Quelle; die Determinismus-Grenzen der GPU (daher 3 Seeds).
- **Bezug zur Materialwissenschaft:** Der Martensitanteil bestimmt die Festigkeit, deshalb ist ein Fehler von 2 pp relevant.
- **Passende Preiskategorien 2026:** Anthropic (best agent-driven project / Overall), „Outstanding application of AI to microscopy“, ggf. „Best Use of Valency MCP“, falls wir es für die Literatursuche nutzen.

---

## 6. Quellen

- Hackathon 3 (2026): <https://kaliningroup.github.io/mic_hackathon_3/> · [Awards](https://kaliningroup.github.io/mic_hackathon_3/awards/) · [FAQ](https://kaliningroup.github.io/mic_hackathon_3/faq/)
- Hackathon 2 (2025): [Summary](https://kaliningroup.github.io/mic_hackathon_2/summary/) · [Awards](https://kaliningroup.github.io/mic_hackathon_2/awards/) · [Submissions](https://kaliningroup.github.io/mic_hackathon_2/submissions/)
- Hackathon 1 (2024): <https://kaliningroup.github.io/mic-hackathon/> · [Projects](https://kaliningroup.github.io/mic-hackathon/projects/)
- Alle Repos, Docs und Videos sind oben bei den jeweiligen Projekten verlinkt.
