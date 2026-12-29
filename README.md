# conjug
A cli app that conjugates verbs (en/fr/de)

## setup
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

## usage
python3 main.py get language verb

example:
```bash
python3 main.py get fr avoir
```
<details>
<summary>Output</summary>

```json

{
    "Infinitif": "avoir",
    "Indicatif": {
        "Présent": [
            "j’ai",
            "tu as",
            "il/elle/on a",
            "nous avons",
            "vous avez",
            "ils/elles ont"
        ],
        "Passé composé": [
            "j’ai eu",
            "tu as eu",
            "il/elle/on a eu",
            "nous avons eu",
            "vous avez eu",
            "ils/elles ont eu"
        ],
        "Imparfait": [
            "j’avais",
            "tu avais",
            "il/elle/on avait",
            "nous avions",
            "vous aviez",
            "ils/elles avaient"
        ],
        "Plus-que-parfait": [
            "j’avais eu",
            "tu avais eu",
            "il/elle/on avait eu",
            "nous avions eu",
            "vous aviez eu",
            "ils/elles avaient eu"
        ],
        "Passé simple": [
            "j’eus",
            "tu eus",
            "il/elle/on eut",
            "nous eûmes",
            "vous eûtes",
            "ils/elles eurent"
        ],
        "Passé antérieur": [
            "j’eus eu",
            "tu eus eu",
            "il/elle/on eut eu",
            "nous eûmes eu",
            "vous eûtes eu",
            "ils/elles eurent eu"
        ],
        "Futur simple": [
            "j’aurai",
            "tu auras",
            "il/elle/on aura",
            "nous aurons",
            "vous aurez",
            "ils/elles auront"
        ],
        "Futur antérieur": [
            "j’aurai eu",
            "tu auras eu",
            "il/elle/on aura eu",
            "nous aurons eu",
            "vous aurez eu",
            "ils/elles auront eu"
        ]
    },
    "Subjonctif": {
        "Présent": [
            "que j’aie",
            "que tu aies",
            "qu’il/elle/on ait",
            "que nous ayons",
            "que vous ayez",
            "qu’ils/elles aient"
        ],
        "Passé": [
            "que j’aie eu",
            "que tu aies eu",
            "qu’il/elle/on ait eu",
            "que nous ayons eu",
            "que vous ayez eu",
            "qu’ils/elles aient eu"
        ],
        "Imparfait": [
            "que j’eusse",
            "que tu eusses",
            "qu’il/elle/on eût",
            "que nous eussions",
            "que vous eussiez",
            "qu’ils/elles eussent"
        ],
        "Plus-que-parfait": [
            "que j’eusse eu",
            "que tu eusses eu",
            "qu’il/elle/on eût eu",
            "que nous eussions eu",
            "que vous eussiez eu",
            "qu’ils/elles eussent eu"
        ]
    },
    "Conditionnel": {
        "Présent": [
            "j’aurais",
            "tu aurais",
            "il/elle/on aurait",
            "nous aurions",
            "vous auriez",
            "ils/elles auraient"
        ],
        "Passé": [
            "j’aurais eu",
            "tu aurais eu",
            "il/elle/on aurait eu",
            "nous aurions eu",
            "vous auriez eu",
            "ils/elles auraient eu"
        ]
    },
    "Impératif": {
        "Présent": [
            "aie",
            "ayons",
            "ayez"
        ],
        "Passé": [
            "aie eu",
            "ayons eu",
            "ayez eu"
        ]
    }
}

```
</details>
