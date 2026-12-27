import requests
from bs4 import BeautifulSoup
from rich.table import Table

def structure(name):
    return {
    "name": name,
    "rows": [],
    "present": [],
    "past": []
}

class EnVerb:
    def __init__(self, v):
        URL = f"https://en.wiktionary.org/api/rest_v1/page/html/{v}#Conjugation"
        headers = {"User-Agent": "YourApp/1.0 (https://yourdomain.com/contact; you@email.com)"}
        page = requests.get(URL, headers=headers)
        self.soup = BeautifulSoup(page.content, 'html.parser')
        self.result = structure(v)
    
    def accumulate(self):
        table = self.soup.find("table", class_="inflection-table")
        wrow = table.find("a", string="present tense").parent.parent
        for row in wrow.find_next_siblings("tr"):
            for i, column in enumerate(row.find_all("td")):
                if column.get("class")!=["separator"]:
                    t = column.get_text()
                    t = t.replace("\n", "")
                    diff = t.split(", ")
                    v = ""
                    for p in diff:
                        if p[0]==" ": p=p[1:]
                        if p.find("†")==-1 and p.find("1")==-1:
                            v = v+p if len(v)==0 else v+"/"+p
                    if i%2 == 0:
                        self.result["present"].append(v)
                    else:
                        self.result["past"].append(v)
            for r in row.find_all("th"):
                self.result["rows"].append(r.get_text())
        return self.result

def makeTable(d):
    table = Table(title="to "+d["name"], caption=f"scraped from en.wkitionary.org")
    
    table.add_column()
    table.add_column("Present", justify="full")
    table.add_column("Past", justify="full")
    
    for i in range(7):
        if len(d["past"])==7:
            table.add_row(d["rows"][i], d["present"][i], d["past"][i], end_section=True)
        else:
            if i>=3: table.add_row(d["rows"][i], d["present"][i], d["past"][i-1], end_section=True)
            else: table.add_row(d["rows"][i], d["present"][i], d["past"][i], end_section=True)
    
    return table
