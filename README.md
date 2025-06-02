# PortfolioBuilder

A small solo project to generate random personal project ideas and scaffold a lightweight repo plan. The goal is to mimic a real hobby workflow: small steps, spaced commits, and pragmatic scope.

## What it does
- Generates random project ideas across domains (web2/web3/tools/ai/bot/scripts/science/learning)
- Produces a brief plan breakdown with tasks
- Emits a suggested directory layout and next steps

This is intentionally minimal and not meant to be executed; it’s a writing-and-planning helper for solo tinkering.

## Structure
```
.
├── README.md
├── portfolio_builder/
│   ├── __init__.py
│   ├── generator.py
│   └── templates.py
├── scripts/
│   └── demo.py
└── tests/
    └── test_generator.py
```

## Usage (conceptual)
```
python scripts/demo.py
```

## License
MIT

