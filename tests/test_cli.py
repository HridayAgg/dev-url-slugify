"""Tests for the command-line entry point in dev_url_slugify/cli.py."""

import os
import subprocess
import sys
from pathlib import Path

import pytest

from dev_url_slugify import __version__
from dev_url_slugify.cli import build_parser, main

SRC_DIR = Path(__file__).resolve().parents[1] / "src"


def test_parser_defaults_name_to_world():
    assert build_parser().parse_args([]).name == "world"


def test_parser_keeps_given_name():
    assert build_parser().parse_args(["Héllo Wörld"]).name == "Héllo Wörld"


def test_parser_uses_product_name_as_prog():
    assert build_parser().prog == "dev_url_slugify"


def test_main_defaults_to_world(capsys):
    assert main([]) == 0
    assert capsys.readouterr().out == "hello, world\n"


def test_main_greets_given_name(capsys):
    assert main(["factory"]) == 0
    assert capsys.readouterr().out == "hello, factory\n"


def test_main_reads_sys_argv_when_argv_is_omitted(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["dev_url_slugify", "ci"])
    assert main() == 0
    assert capsys.readouterr().out == "hello, ci\n"


def test_version_flag_prints_version_and_exits_zero(capsys):
    with pytest.raises(SystemExit) as excinfo:
        main(["--version"])
    assert excinfo.value.code == 0
    assert capsys.readouterr().out.strip() == __version__


def test_help_flag_exits_zero(capsys):
    with pytest.raises(SystemExit) as excinfo:
        main(["--help"])
    assert excinfo.value.code == 0
    out = capsys.readouterr().out
    assert "usage:" in out
    assert "--version" in out


def test_unknown_option_exits_two_with_usage_on_stderr(capsys):
    with pytest.raises(SystemExit) as excinfo:
        main(["--nope"])
    assert excinfo.value.code == 2
    err = capsys.readouterr().err
    assert "usage:" in err
    assert "--nope" in err


def test_extra_positional_argument_exits_two(capsys):
    with pytest.raises(SystemExit) as excinfo:
        main(["one", "two"])
    assert excinfo.value.code == 2
    assert "usage:" in capsys.readouterr().err


def test_running_the_module_as_a_script():
    env = os.environ.copy()
    env["PYTHONPATH"] = os.pathsep.join(
        filter(None, [str(SRC_DIR), env.get("PYTHONPATH", "")])
    )
    proc = subprocess.run(
        [sys.executable, "-m", "dev_url_slugify.cli", "ci"],
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )
    assert proc.returncode == 0
    assert proc.stdout == "hello, ci\n"
    assert proc.stderr == ""
