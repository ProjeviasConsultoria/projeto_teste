# projeto_teste

Template básico em Python com:
- estrutura `src/`
- CLI simples
- testes com `pytest`
- CI no GitHub Actions

## Requisitos
- Python 3.11+

## Instalação (dev)
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/Mac: source .venv/bin/activate
pip install -e .
pip install pytest
```

## Rodar
```bash
python -m projeto_teste --name Rodrigo
# ou, após instalar:
projeto-teste --name Rodrigo
```

## Testes
```bash
pytest -q
```
