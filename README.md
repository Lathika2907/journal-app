# Journal App

A command-line journaling app in Python that records daily mood, habits and notes, plus a Jupyter notebook that analyzes mood, word and habit patterns.

## Features
- Add daily entries with a mood (chosen from a menu), habits and free-text notes
- View all saved entries
- Entries are saved to a JSON file after every addition
- Input is cleaned automatically (consistent mood names, no stray spaces in habits)
- Notebook analysis: mood distribution, most-used words, habit frequency, and which habits show up on happy vs. other days

## Tech
Python (OOP, file I/O, JSON), `collections.Counter`, Jupyter Notebook

## How to run

**The app**
```bash
python journal_app.py
```

**The notebook**

The app and the notebook both read `journal_data.json`, which is not included in the repo because it holds personal entries. To try it, copy `sample_data.json` and name the copy `journal_data.json`, then run the app or open `Journal_Analysis.ipynb`.

## Project structure
```
journal_app.py          # CLI journal app
Journal_Analysis.ipynb  # mood, word and habit analysis
sample_data.json        # example entries
```

## Ideas for next steps
- Mood-over-time chart with matplotlib
- Search entries by date or mood
- Edit and delete entries
