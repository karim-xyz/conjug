import requests
from bs4 import BeautifulSoup

def structure(inf):
    return {
        "Infinitif": inf,
        "Indicatif": {
            "Présent": [],
            "Passé composé" : [],
            "Imparfait": [],
            "Plus-que-parfait": [],
            "Passé simple" : [],
            "Passé antérieur" : [],
            "Futur simple" : [],
            "Futur antérieur" : []
        },
        "Subjonctif": {
            "Présent": [],
            "Passé": [],
            "Imparfait": [],
            "Plus-que-parfait": []
        },
        "Conditionnel": {
            "Présent": [],
            "Passé": []
        },
        "Impératif": {
            "Présent": [],
            "Passé": []
        }
    }

class VerbeFr:
    def __init__(self, v):
        URL = f"https://fr.wiktionary.org/api/rest_v1/page/html/Conjugaison:fran%C3%A7ais%2F{v}"
        headers = {"User-Agent": "YourApp/1.0 (https://yourdomain.com/contact; you@email.com)"}
        page = requests.get(URL, headers=headers)
        self.soupe = BeautifulSoup(page.content, 'html.parser')
        self.resultat = structure(v)
    
    def naviguer(self):
        modes = self.soupe.find_all("h3")[1:5]
        for mode in modes:
            element = mode.find_next_sibling("div")
            temps = element.find_all("th")
            for temp in temps:
                table = temp.parent.parent
                lignes = table.find_all("tr")[1:]
                for ligne in lignes:
                    colonnes = ligne.find_all("td")
                    if len(colonnes)>1: verbe = colonnes[0].get_text() + colonnes[1].get_text()
                    else: verbe = colonnes[0].get_text()
                    while "\xa0" in verbe:
                        pos = verbe.find("\xa0")
                        verbe = verbe[:pos]+" "+verbe[pos+1:]
                    verbe = verbe.strip()
                    chemain = [mode.get_text().strip(), temp.get_text()]
                    self.resultat[chemain[0]][chemain[1]].append(verbe)
        return self.resultat

