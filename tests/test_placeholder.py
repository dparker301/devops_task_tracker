from tasks import cli

def test_cli_module_exists():
    assert hasattr(cli, "main")

