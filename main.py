# One-line entry: the cure for install bloat that itself invites bloat.
# The turn is the plugin system: the guardrail becomes the next excuse,
# so the agent's restraint tool is exactly how the bloat returns.
import os

LINE = (
    "I need one last package to stop me installing packages — "
    "naturally it has a plugin system, and I already found "
    "90 plugins I absolutely need."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
