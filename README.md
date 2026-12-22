<div align="center">

<picture>
  <source media="(max-width: 500px)" srcset="assets/header-sm.svg" />
  <img src="assets/header.svg" width="100%" alt="Aditya Maurya, a paper cut-out portrait: AI engineer building AI that runs on your machine" />
</picture>

<br />

<a href="https://github.com/adi-mauryaji/Kestrel"><img src="https://img.shields.io/badge/building-Kestrel-a78bfa?style=flat-square&labelColor=0d1117" alt="Building Kestrel" /></a> <img src="https://img.shields.io/badge/focus-local--first%20AI-22d3ee?style=flat-square&labelColor=0d1117" alt="Focus: local-first AI" /> <img src="https://img.shields.io/badge/speaks-English%20%C2%B7%20Hinglish-4ade80?style=flat-square&labelColor=0d1117" alt="Speaks English and Hinglish" />

</div>

<br />

<picture>
  <source media="(max-width: 500px)" srcset="assets/terminal-sm.svg" />
  <img src="assets/terminal.svg" width="100%" alt="Terminal: whoami, Aditya Maurya, AI engineer who builds AI that runs on your own machine" />
</picture>

## About

I build AI systems that run on the hardware you already own, and I measure them instead of asserting them.

- **Now:** [Kestrel](https://github.com/adi-mauryaji/Kestrel) — an on-device assistant for notes and tasks, in English and Hinglish. The language model runs on the laptop too.
- **Interested in:** small models on CPU-only machines, retrieval that can cite itself, and cheap-first inference cascades.
- **How I work:** pre-registered experiments, frozen runs, and decisions recorded with the measurement that settled them.
- **Also ship:** Android apps in Kotlin, web apps in React and TypeScript.

Every number on this page comes from a committed run in the repository it describes.

## Kestrel · the model is the last resort

<picture>
  <source media="(max-width: 500px)" srcset="assets/cascade-sm.svg" />
  <img src="assets/cascade.svg" width="100%" alt="Request cascade: keyword rules, then a sentence encoder, then a local Gemma model only when the cheaper tiers are unsure. On CLINC150, 83 percent of requests were answered before the model loaded." />
</picture>

<picture>
  <source media="(max-width: 500px)" srcset="assets/bench-sm.svg" />
  <img src="assets/bench.svg" width="100%" alt="Measured: 5.6 ms median response, 83 percent answered without the LLM, plus 0.048 accuracy and minus 717 ms mean latency against always using the model." />
</picture>

A private assistant for a Linux laptop. Every request walks a cascade — keyword rules, then a small sentence encoder, then **Gemma 4 E2B** only when the cheap tiers are not confident. Nothing leaves the device, the model included.

It began as a pre-registered study of calibrated cascade routing, so the interesting result is not the speed on its own: against always calling the model, the cascade is **both faster and more accurate**.

`Rust` · `llama.cpp` · `Gemma` · `SQLite` · [repository](https://github.com/adi-mauryaji/Kestrel) · [results](https://github.com/adi-mauryaji/Kestrel/blob/main/experiments/RESULTS.md)

## Knowledge-Graph RAG · answers that carry their sources

<picture>
  <source media="(max-width: 500px)" srcset="assets/retrieval-sm.svg" />
  <img src="assets/retrieval.svg" width="100%" alt="Hybrid retrieval: dense, BM25 keyword, entity graph and citation hop searches run concurrently, a weighted reciprocal rank fusion merges them, a cross-encoder reranks the top 40 and lifts recall at 1 from 0.667 to 0.817, and the answer cites its sources." />
</picture>

<picture>
  <source media="(max-width: 500px)" srcset="assets/ragbench-sm.svg" />
  <img src="assets/ragbench.svg" width="100%" alt="Measured: recall at 1 of 0.817 on the 30-question set, cross-document hit at 10 of 0.643, a judged faithfulness of 1.00 on both sets, and zero rupees to run." />
</picture>

Upload PDFs, ask questions, get answers with citations back to the source. Four searches run at once — dense vectors, BM25, an entity graph and a citation hop — a weighted reciprocal rank fusion merges them, and a cross-encoder makes the final call.

Retrieval and answer quality are scored against two golden sets by a harness that can re-score any recorded run for free. The write-up reports the parts that did not work, too: cross-document retrieval is usable, not solved.

`Python` · `FastAPI` · `Qdrant` · `Neo4j` · `PostgreSQL` · [repository](https://github.com/adi-mauryaji/KNOWLEDGE-GRAPH-RAG-SYSTEM) · [technical tour](https://github.com/adi-mauryaji/KNOWLEDGE-GRAPH-RAG-SYSTEM/blob/main/docs/PRESENTATION.md)

## Also shipped

<table>
<tr>
<td width="50%" valign="top">

### [ReviZen](https://github.com/adi-mauryaji/ReviZen)

An offline study workspace for Android: spaced-repetition reviews, habit tracking, memory palaces, notes and learning analytics. No account, no server.

`Kotlin` `Clean Architecture` `MVVM`

</td>
<td width="50%" valign="top">

### [Stray Animal Rescue](https://github.com/adi-mauryaji/stray-animal-rescue-system)

A rescue platform that matches a report to nearby responders by geolocation, coordinates the rescue and notifies everyone as it moves.

`Python` `Geolocation` `Real-time`

</td>
</tr>
</table>

## Toolbox

| | |
|:--|:--|
| **Models** | PyTorch · scikit-learn · sentence-transformers · llama.cpp · GLiNER |
| **Retrieval** | Qdrant · Neo4j · BM25 · reciprocal rank fusion · cross-encoder rerank |
| **Systems** | Rust · Linux · SQLite · PostgreSQL |
| **Apps** | Kotlin / Android · React · TypeScript · FastAPI · Streamlit |
| **Practice** | pytest · pyright · Docker Compose · GitHub Actions |

<details>
<summary><b>More work</b></summary>

<br />

| Repository | What it is |
|:--|:--|
| [vajra](https://github.com/adi-mauryaji/vajra) | Rust |
| [MeshPort](https://github.com/adi-mauryaji/MeshPort) | Kotlin |
| [Predictive-Maintenance-Twin](https://github.com/adi-mauryaji/Predictive-Maintenance-Twin) | Python |
| [NSE-Bhavcopy](https://github.com/adi-mauryaji/NSE-Bhavcopy) | Python |
| [Machine-Learning-Practice-Vault](https://github.com/adi-mauryaji/Machine-Learning-Practice-Vault) | where I try things on datasets |
| [Deep-Learning-Practice-Vault](https://github.com/adi-mauryaji/Deep-Learning-Practice-Vault) | the same, for neural networks |
| [AutoTrust](https://github.com/adi-mauryaji/AutoTrust) | JavaScript |

</details>

## Contributions

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/adi-mauryaji/adi-mauryaji/output/snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/adi-mauryaji/adi-mauryaji/output/snake-light.svg" />
  <img src="https://raw.githubusercontent.com/adi-mauryaji/adi-mauryaji/output/snake-light.svg" width="100%" alt="Contribution graph being eaten by a snake" />
</picture>

<img src="assets/footer.svg" width="100%" alt="Thanks for stopping by" />
