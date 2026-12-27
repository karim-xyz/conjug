import typer
from typing_extensions import Annotated
from rich.console import Console
from en import EnVerb, makeTable

console = Console()

app = typer.Typer()

@app.command()
def get(lang: Annotated[str, typer.Argument()],#todo: system lang
        v:    Annotated[str, typer.Argument()]):
    if lang == None:
        input("please select a language (en/fr/de): ")
    if lang not in ["en", "fr", "de"]:
        print("invalid language")
    else:
        if lang == "en":
            verb = EnVerb(v)
            console.print(makeTable(verb.accumulate()))
        else:
            print("under development")

@app.command()
def test():
    print("under developement")

if __name__=="__main__":
    app()
