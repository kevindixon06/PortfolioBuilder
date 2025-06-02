from __future__ import annotations

import random
from dataclasses import dataclass
from datetime import datetime
from typing import List

from .templates import DOMAINS, TOPICS, TASKS, pick


@dataclass
class ProjectIdea:
    name: str
    domain: str
    topic: str
    created_at: datetime


def generate_project_idea(seed: int | None = None) -> ProjectIdea:
    rng = random.Random(seed)
    domain = pick(DOMAINS, rng)
    # 50/50 web2 vs web3 preference nudge
    if rng.random() < 0.5:
        domain = pick(["web2", "web3"], rng)
    topic = pick(TOPICS, rng)
    name = f"{topic}-{domain}"
    return ProjectIdea(name=name, domain=domain, topic=topic, created_at=datetime.utcnow())


def render_plan(idea: ProjectIdea, rng_seed: int | None = None) -> List[str]:
    rng = random.Random(rng_seed)
    steps = TASKS[:]
    rng.shuffle(steps)
    return [f"- {step}" for step in steps]

