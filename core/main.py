import click
from server import main


@click.command()
@click.option("--port", default=3000, type=int)
@click.option("--origin", default="http://dummyjson.com")
def run(port, origin):
    click.echo('forwarding request...')
    click.echo('connected to the server successfully...')
    main()


if __name__ == '__main__':
    run()