import typer

app = typer.Typer()


@app.command()
def backtest() -> None:
    """Runs backtest"""
    print("Running backtest...")
