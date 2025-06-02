from portfolio_builder import generate_project_idea, render_plan


def main():
    idea = generate_project_idea()
    print(f"Idea: {idea.name} ({idea.domain})")
    print("Plan:")
    for s in render_plan(idea):
        print(s)


if __name__ == "__main__":
    main()

