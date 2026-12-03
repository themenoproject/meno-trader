import typer

from .backtest import app as backest_app
from .data import app as data_app
from .metrics import app as metrics_app
from .trade import app as trade_app

app = typer.Typer()

app.add_typer(backest_app)
app.add_typer(trade_app)
app.add_typer(metrics_app)
app.add_typer(data_app)
