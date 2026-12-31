from importlib.metadata import version
from typing import Annotated

import typer

app = typer.Typer(add_completion=False, rich_markup_mode=None)


@app.command("configuray")
def main(
    ctx: typer.Context,
    show_version: Annotated[
        bool, typer.Option("--version", help="Show the installed version and exit.")
    ] = False,
) -> None:
    """Configuray command-line interface."""
    if show_version:
        typer.echo(version("configuray"))
    else:
        typer.echo(ctx.get_help())
