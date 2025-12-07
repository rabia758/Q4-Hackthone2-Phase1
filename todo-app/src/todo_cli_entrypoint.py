"""Console script for todo app."""

def main():
    """Main entry point for the todo CLI."""
    from src.cli.main import main as cli_main
    return cli_main()

if __name__ == "__main__":
    main()