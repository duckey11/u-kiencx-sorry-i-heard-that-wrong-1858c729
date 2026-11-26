"""Entry for make.fun bounty "Sorry, I Heard That Wrong".

The joke: the speaker confuses a music request with a payment command,
so it wires eighty dollars to the owner's ex-girlfriend Jazmin. The final
beat flips the whole apology from a harmless mix-up into a small disaster:
she does not return the money or ask what happened, she answers "finally"
with a heart emoji, as if the payment were a long-overdue romantic gesture.
The speaker's flat, helpful tone makes the escalating damage funnier.
"""

ENTRY = "Sorry, I heard 'play jazz' as 'pay Jaz,' so I sent $80 to your ex Jazmin, who just texted back 'finally' with a heart emoji."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
