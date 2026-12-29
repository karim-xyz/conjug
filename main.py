import typer, json
from typing_extensions import Annotated
from rich.console import Console
from yaspin import yaspin
from scrape import accumulate

console = Console()
spinner = yaspin()

app = typer.Typer(no_args_is_help=True)

@app.command()
def get(lang: Annotated[str, typer.Argument(help="the verb's language (en/fr/de)")],#todo: system lang
        v:    Annotated[str, typer.Argument(help="the verb in bare infinitif")],
        file: Annotated[str, typer.Option("--file", "-f", help="makes a file containing the output (json)")]=None):
    if lang == None:
        input("please select a language (en/fr/de): ")
    if lang not in ["en", "fr", "de"]:
        print("invalid language")
    else:
        spinner.start()
        data = accumulate(lang, v)
        spinner.stop()
        if file=="json":
            with open(f"{v}.json", "w") as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
                console.print(f"[green]file created {v}.json[/green]")
        else:
            console.print(data)

@app.command()
def test():
    print("under developement")

if __name__=="__main__":
    app()
