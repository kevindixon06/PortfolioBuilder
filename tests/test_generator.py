from portfolio_builder.generator import generate_project_idea, render_plan


def test_generate_project_idea_basic():
    idea = generate_project_idea(seed=42)
    assert idea.name
    assert idea.domain in {"web2", "web3", "tools", "trading", "ai", "bot", "scripts", "science", "learning"}


def test_render_plan_steps():
    idea = generate_project_idea(seed=1)
    steps = render_plan(idea, rng_seed=123)
    assert steps and steps[0].startswith("- ")

