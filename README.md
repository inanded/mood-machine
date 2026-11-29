# The Mood Machine (Year 13)

An interactive site for teaching neural networks with PyTorch, built around the Mood Machine: an AI that reads the mood of cartoon emoji faces. Eleven sessions for Cambridge International AS & A Level Computer Science 9618, Topic 18.1, plus optional AI Olympiad extensions.

## What's Included

- **11 session pages** (`session1.html`–`session11.html`) with short section videos, interactive widgets, and starter Jupyter notebooks (`downloads/session2-starter.ipynb`–`session11-starter.ipynb`; Session 1 has no code).
- **Reference & setup pages:** `setup.html` (Jupyter walkthrough), `glossary.html` (Topic 18.1 terms), and `cheatsheet.html` (PyTorch patterns with plain-English steps).
- **Olympiad extensions:** `olympiad.html` (`MoodCNN`, augmentation, precision/recall/F1) and `ioai-task.html` (**Double Agent Faces**, adapted from IOAI 2026 *Double Agent Dilemma*, bundled in `downloads/double-agent-faces.zip`).

Worked teacher notebooks are kept separately and are not in this repository.

## Running Locally

To run the starter notebooks on a student or home machine (Python 3.11–3.13):

```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
pip install matplotlib pillow notebook
```

On macOS or Linux, omit `--index-url ...` and run `python3 -m notebook` inside your `mood-machine` folder (on Windows, double-click `downloads/Start Jupyter.bat`).

To preview the website locally with full clipboard, download and `localStorage` support, serve the folder over HTTP (for example `py -3 -m http.server`) rather than opening `index.html` via `file://`.

AILitKit · Matthew Wemyss
