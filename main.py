import os

# Snooze excuse: the dream has a plot and the alarm is interrupting it.
# Draft note: five more minutes is the ask, stated up front.
# Resigning mid-dream gives sleep a storyline worth finishing.
# The boss's face is the payoff the sleeper refuses to miss.
# Waking now would waste the best scene of the night.
# The alarm is treated like a person who can be reasoned with.
# One sentence, spoken half asleep.
TEXT = (
    "Five more minutes — I was mid-dream resigning from this job, and "
    "I am not waking up before I see my boss's face."
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
