import os

FORMULA = """SUBJECTS (pick 1):
1. {{first_name}}, quick idea for {{company}}
2. {{company}} + {{pain}}?
3. Saw {{specific_trigger}} — worth a look?
4. Cut {{pain}} at {{company}}?
5. {{proof_metric}} for {{company}}?

FILL FAST: trigger = hire, launch, funding, post; proof = "X cut Y by Z% in 30 days".

Hi {{first_name}},

Saw {{specific_trigger}} at {{company}} — congrats. Teams at that stage usually hit {{pain}}, and it quietly costs time weekly.

{{product}} helps teams {{outcome}} without {{common_cost}}. {{proof}}. It works alongside {{current_tool}} — no rip-and-replace.

Worth a look? Reply "send" and I'll share a 2-min demo and pricing for {{company}} — no call needed.

— {{sender_name}}, {{sender_title}}

FOLLOW-UP 1 (day 3):
Hi {{first_name}}, floating this up. If {{pain}} isn't a priority, reply "no" and I'll close the loop. If it is, want the demo?

FOLLOW-UP 2 (day 7):
Hi {{first_name}}, I'll assume {{pain}} is handled and close this out. If it resurfaces, reply "send" anytime."""


def main() -> None:
    text = FORMULA
    assert text.strip(), "formula must not be blank"
    assert 1 <= len(text) <= 1000, f"formula must be 1-1000 characters, got {len(text)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
