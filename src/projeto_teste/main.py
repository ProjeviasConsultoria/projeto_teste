from __future__ import annotations
import argparse


def run(name: str, upper: bool = False) -> str:
    msg = f"Olá, {name}!"
    return msg.upper() if upper else msg


def cli() -> None:
    parser = argparse.ArgumentParser(prog="projeto-teste")
    parser.add_argument("--name", default="mundo", help="Nome para cumprimentar")
    parser.add_argument("--upper", action="store_true", help="Colocar em maiúsculas")
    args = parser.parse_args()

    print(run(args.name, upper=args.upper))
