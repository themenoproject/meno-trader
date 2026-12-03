import typer

app = typer.Typer()


@app.command()
def trade() -> None:
    """Runs live trading"""
    print("Running live trading...")
