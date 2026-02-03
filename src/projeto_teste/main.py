from __future__ import annotations

import argparse


def run(name: str) -> str:
    return f"Olá, {name}!"


def cli() -> None:
    parser = argparse.ArgumentParser(prog="projeto-teste")
    parser.add_argument("--name", default="mundo", help="Nome para cumprimentar")
    args = parser.parse_args()

    print(run(args.name))
