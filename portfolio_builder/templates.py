DOMAINS = [
    "web2", "web3", "tools", "trading", "ai", "bot", "scripts", "science", "learning",
]

TOPICS = [
    "notetaker", "portfolio-builder", "market-screener", "image-tagging", "habit-tracker",
    "cli-helper", "static-site", "visualizer", "data-cleaner", "pdf-annotator",
]

TASKS = [
    "scaffold repo",
    "write README draft",
    "define minimal API",
    "stub tests",
    "add example script",
    "document usage",
    "polish wording",
    "refactor names",
]

def pick(seq, rng):
    return rng.choice(seq)

