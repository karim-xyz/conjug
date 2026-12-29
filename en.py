import requests
from bs4 import BeautifulSoup

def structure(inf):
    return {
        "bare": inf,
        "rows": [],
        "Present": [],
        "Past": []
    }

class EnVerb:
    def __init__(self, v):
        URL = f"https://en.wiktionary.org/api/rest_v1/page/html/{v}#Conjugation"
        headers = {"User-Agent": "YourApp/1.0 (https://yourdomain.com/contact; you@email.com)"}
        page = requests.get(URL, headers=headers)
        self.soup = BeautifulSoup(page.content, 'html.parser')
        self.result = structure(v)
    
    def navigate(self):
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
                        self.result["Present"].append(v)
                    else:
                        self.result["Past"].append(v)
                        if column.get("rowspan", 1)=="2":
                            self.result["Past"].append(v)
            for r in row.find_all("th"):
                self.result["rows"].append(r.get_text())
        return self.result

