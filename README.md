# Conjug
A cli app that conjugates verbs (en/fr/de)
![screenshot](screenshot.png)

## Setup
1- clone the repo
```bash
git clone https://github.com/karim-xyz/conjug
cd conjug
```

2- install dependencies
```bash
pip install -r requirements.txt # a venv is recommended
```
note: typer is set to <0.29 for it to work in termux (my current setup), newer versions should work fine on pc

## Commands
python3 main.py get language verb

example:
```bash
python3 main.py get en have
```
the output should be same as the screenshot above

