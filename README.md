# StoryForge

*A progressive text-generation engine — from statistical baselines to fine-tuned language models — trained on classic speculative fiction, then personalized to a single author's voice.*

---

## Overview

StoryForge is a personal ML project that builds four increasingly sophisticated text-generation systems, all trained on the same problem: generating speculative-fiction-style prose. Rather than learning one technique in isolation, this project compares them side by side —

1. an n-gram / Markov chain baseline,
2. a statistical style-fingerprint analysis,
3. a character-level RNN/LSTM,
4. a fine-tuned pretrained transformer —

culminating in a model fine-tuned on the author's own novel, so the final system writes in a style shaped by both classic speculative fiction and a personal authorial voice.

## Why

Most people learn NLP/ML through disconnected tutorials — one for Markov chains, one for RNNs, one for Hugging Face fine-tuning — without ever comparing them on the *same* data and problem. StoryForge fixes that by running all four approaches through one consistent pipeline.

## Corpus

Base training corpus (Phases 1-3): public-domain classic speculative fiction — Shelley, Wells, Verne, Stevenson, Doyle, and Poe — pulled from Project Gutenberg. See `phase0_download_and_clean.py`.

Fine-tuning corpus (Phase 4): the author's own unpublished manuscript, *Cherala Princess* (~75,000 words). Kept out of this repo (see `.gitignore`) since it's unpublished work.

## Tech Stack

| Layer | Tool |
|---|---|
| Language | Python 3.14 |
| Data handling | `requests`, `re`, `nltk` |
| Phase 1 (n-gram) | Pure Python (no ML libraries) |
| Phase 2 (style analysis) | `nltk` |
| Phase 3 (char-RNN/LSTM) | `PyTorch` (planned) |
| Phase 4 (fine-tuning) | Hugging Face `transformers` + `peft` (LoRA) (planned) |
| Interface | `Streamlit` (planned) |

## Project Structure

```
storyforge/
├── phase0_download_and_clean.py   # corpus download + cleaning
├── phase1_ngram.py                # Markov chain baseline (bigram + trigram)
├── phase2_style_analysis.py       # style fingerprinting (sentence length, TTR, dialogue ratio)
├── requirements.txt
├── .gitignore
└── README.md
```

Note: `data/` (downloaded corpus), `outputs/` (generated samples), and the personal manuscript file are excluded from version control — see `.gitignore`.
## Getting Started

```bash
git clone https://github.com/ananyabajpai729-ctrl/storyforge.git
cd storyforge
python -m venv .venv
.venv\Scripts\Activate.ps1        # Windows PowerShell
pip install -r requirements.txt
python phase0_download_and_clean.py
python phase1_ngram.py
python phase2_style_analysis.py
```

## Roadmap

- [x] Phase 0 — Corpus download & cleaning
- [x] Phase 1 — N-gram / Markov chain baseline (bigram + trigram)
- [x] Phase 2 — Style fingerprinting (sentence length, vocabulary richness, dialogue ratio)
- [ ] Phase 3 — Character-level RNN/LSTM
- [ ] Phase 4 — Fine-tuned transformer (base corpus → personal manuscript)
- [ ] Phase 5 — Streamlit comparison interface + evaluation write-up

### Findings so far (Phase 2)

Comparing *Cherala Princess* against the classics corpus:
- Sentence length: 19.3 words/sentence vs. 24.9 (contemporary prose runs shorter than 19th-century prose)
- Dialogue ratio: ~35% vs. ~37% (nearly identical across both)
- Vocabulary richness (TTR): not directly comparable due to the large difference in corpus size

## License

Code in this repository is free to use and adapt. The base training corpus consists of public-domain texts from Project Gutenberg — see [gutenberg.org/policy/license.html](https://www.gutenberg.org/policy/license.html). The personal fine-tuning manuscript is the author's own unpublished work and is not included in this repository.
