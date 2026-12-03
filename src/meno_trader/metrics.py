import typer

app = typer.Typer()


@app.command()
def metrics() -> None:
    """Retrieves and displays portfolio metrics"""
    print("Getting metrics...")
