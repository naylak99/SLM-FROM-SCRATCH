# SLM from scratch 

## Quickstart

```bash
# create & activate venv
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
# source venv/bin/activate

# install deps
pip install -r requirements.txt

# run
python main.py
```

## Layout

```
SLM-from-scratch/
├── .vscode/
│   ├── launch.json
│   └── settings.json
├── data/
│   └── .gitkeep
├── src/
│   └── slm_from_scratch/
│       ├── __init__.py
│       └── pipeline.py
├── tests/
│   └── test_import.py
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

## Push to GitHub

```bash
git init
git branch -M main
git remote add origin https://github.com/naylak99/SLM-from-scratch.git
git add .
git commit -m "Initial commit: SLM from scratch "
git push -u origin main
```
