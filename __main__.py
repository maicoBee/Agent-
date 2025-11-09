
import click
from .runner import AgentRunner
from .db import init_db, add_task, list_tasks
from .config import cfg

@click.command()
@click.option("--add", "add_text", type=str, help="Neue Aufgabe hinzufügen")
@click.option("--due", "due_at", type=str, help="Fälligkeitszeit 'YYYY-MM-DD HH:MM'")
@click.option("--list", "do_list", is_flag=True, help="Aufgaben auflisten")
@click.option("--tick", is_flag=True, help="Planer sofort anstoßen")
def main(add_text, due_at, do_list, tick):
    init_db()
    runner = AgentRunner()
    if add_text:
        add_task(add_text, due_at)
        click.echo("Aufgabe hinzugefügt.")
    if do_list:
        tasks = list_tasks()
        if not tasks:
            click.echo("Keine Aufgaben.")
        else:
            for t in tasks:
                click.echo(f"[{t.id}] {t.status} | {t.title} | due={t.due_at}")
    if tick:
        runner.tick_once()

    if not (add_text or do_list or tick):
        click.echo("Starte Agent-Loop (STRG+C zum Beenden) ...")
        runner.run_forever()

if __name__ == "__main__":
    main()
