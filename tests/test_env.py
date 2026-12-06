import json

from transitsieve.cli import main
from transitsieve.env import NUMERIC, PACKAGES, environment


def test_env_names_every_dependency_and_the_numeric_backend(capsys):
    assert main(["env"]) == 0
    record = json.loads(capsys.readouterr().out)
    assert record["python"]["version"].startswith("3.13.")
    assert set(record["packages"]) == set(PACKAGES)
    for name in NUMERIC:
        entry = record["packages"][name]
        assert entry["wheel"], f"{name} was not installed from a wheel"
        assert entry["build"]["blas"]["name"], f"{name} names no BLAS"
    assert len(record["lock"]["sha256"]) == 64


def test_env_is_the_same_twice():
    assert environment() == environment()
