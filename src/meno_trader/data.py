import typer

app = typer.Typer()


@app.command()
def data() -> None:
    """Retrieves latest data and stores locally"""
    print("Syncing data...")
