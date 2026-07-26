# StoryForge

*A progressive text-generation engine — from statistical baselines to fine-tuned language models — trained on classic speculative fiction, then personalized to a single author's voice.*

---

## Overview

StoryForge is a personal ML project that builds **four increasingly sophisticated text-generation systems**, all trained on the same problem: generating speculative-fiction-style prose. Rather than learning one technique in isolation, this project compares them side by side —

1. an n-gram / Markov chain baseline,
2. a statistical style-fingerprint analysis,
3. a character-level RNN/LSTM,
4. a fine-tuned pretrained transformer —

culminating in a model fine-tuned on the author's own novel, so the final system writes in a style shaped by both classic speculative fiction and a personal authorial voice.

## Why

Most people learn NLP/ML through disconnected tutorials — one for Markov chains, one for RNNs, one for Hugging Face fine-tuning — without ever comparing them on the *same* data and problem. StoryForge fixes that by running all four approaches through one consistent pipeline, making the differences (and the "aha" moments) directly visible.

It also produces something genuinely personal: a model that has "read" a curated set of classic influences and then learned to write like a specific author, rather than a generic pretrained voice.

## Corpus

Base training corpus (Phases 1–3): public-domain classic speculative fiction — Shelley, Wells, Verne, Stevenson, Doyle, and Poe — pulled from Project Gutenberg.

Fine-tuning corpus (Phase 4): the author's own published novel, *Winsome Shades of White*.

See [`phase0_download_and_clean.py`](./phase0_download_and_clean.py) for the exact list of texts and download/cleaning logic.

## Tech Stack

| Layer | Tool |
|---|---|
| Language | Python 3.8+ |
| Data handling | `requests`, `re`, `nltk` / `spaCy`, `pandas` |
| Phase 1 (n-gram) | Pure Python (no ML libraries) |
| Phase 2 (style analysis) | `spaCy` / `nltk`, `matplotlib` / `seaborn` |
| Phase 3 (char-RNN/LSTM) | `PyTorch` |
| Phase 4 (fine-tuning) | Hugging Face `transformers` + `peft` (LoRA) |
| Interface | `Streamlit` |
| Experiment tracking | `Weights & Biases` (optional) or CSV logs |

## Project Structure

```
storyforge/
├── phase0_download_and_clean.py   # corpus download + cleaning
├── phase1_ngram/                  # Markov chain baseline
├── phase2_style_analysis/         # style fingerprinting + visualizations
├── phase3_char_rnn/                # PyTorch char-level LSTM
├── phase4_finetune/               # transformer fine-tuning (base corpus + personal book)
├── app/                           # Streamlit comparison interface
├── data/
│   ├── raw/                       # cleaned individual book texts
│   ├── corpus.txt                 # combined base corpus
│   └── corpus_manifest.json       # word counts + metadata
└── README.md
```

## Getting Started

### 1. Clone and set up

```bash
git clone <your-repo-url>
cd storyforge
python -m venv venv
source venv/bin/activate   # on Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Build the corpus (Phase 0)

```bash
python phase0_download_and_clean.py
```

This downloads and cleans the base corpus into `data/corpus.txt`, ready for Phases 1–3. Requires an internet connection.

### 3. Run each phase

Each phase lives in its own folder with its own script/notebook — see the folder's own instructions once added. Phases are meant to be run in order, since later phases compare against earlier ones.

### 4. Launch the comparison app

```bash
streamlit run app/main.py
```

Lets you enter a prompt and see completions from all four models side by side.

## Roadmap

- [x] Phase 0 — Corpus download & cleaning
- [ ] Phase 1 — N-gram / Markov chain baseline
- [ ] Phase 2 — Style fingerprinting
- [ ] Phase 3 — Character-level RNN/LSTM
- [ ] Phase 4 — Fine-tuned transformer (base corpus → personal book)
- [ ] Phase 5 — Streamlit comparison interface + evaluation write-up

### Future ideas
- Interactive collaborative co-writing mode
- Multi-author style blending/interpolation
- Style-consistency checker for long manuscripts
- Public demo deployment (Streamlit Community Cloud)

## License

The generated code in this repository is free to use and adapt. The base training corpus consists of public-domain texts from Project Gutenberg — see [gutenberg.org/policy/license.html](https://www.gutenberg.org/policy/license.html) for terms on redistributing the source texts themselves. The personal fine-tuning corpus (*Winsome Shades of White*) remains the author's own copyrighted work and is not included in this repository.
