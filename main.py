"""One-liner entry: The Microwave's Best Excuse.

The brief asks for the microwave's best excuse, in its own voice, for spinning without heating. This entry does not apologise and does not blame the owner. It reframes the fault as a promotion: the machine is now a rotating display cabinet, and the heating department has retired. A breakdown becomes a career move, which is why the tone stays light and playful. One sentence, no stage direction, no second thought. The specific detail is the promotion, not the failure, so the excuse reads as confidence rather than complaint, and the machine sounds pleased with itself. The machine has been spinning for weeks without ever warming anything, and it has decided to call that a career change. A rotating display cabinet is a real job, just not the one the microwave was hired for, which is the whole joke.
"""
import os

LINE = "I didn't break, I got promoted: I'm a rotating display cabinet now, and the heating department has officially retired."

assert 1 <= len(LINE) <= 280, f"line length {len(LINE)} outside gate 1..280"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
