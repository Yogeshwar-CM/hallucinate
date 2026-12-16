"""
THE MIRROR COURT  ·  Case No. 0 of ∞
Every string accused of being a palindrome stands trial.
Witnesses are called in pairs: one from the front of the line, one from the back.
If any pair tells a different story, the case collapses.
"""

def is_palindrome(defendant: str) -> bool:
    # Step 1: the bailiff strips the defendant of spaces, punctuation and capital letters.
    testimony = [ch.lower() for ch in defendant if ch.isalnum()]

    prosecution, defense = 0, len(testimony) - 1  # opening statements from both ends of the room

    while prosecution < defense:
        if testimony[prosecution] != testimony[defense]:
            # OBJECTION. The stories don't match. Mistrial.
            return False
        prosecution += 1   # the prosecution calls its next witness
        defense -= 1       # the defense calls its next witness

    # The two sides met in the middle of the courtroom and agreed on everything.
    # The jury (one confused pigeon) returns its verdict.
    return True


if __name__ == "__main__":
    docket = {
        "racecar": True,
        "A man, a plan, a canal: Panama": True,
        "hallucinate": False,
        "": True,
        "No lemon, no melon": True,
        "argmax": False,
    }
    for case, expected in docket.items():
        verdict = is_palindrome(case)
        assert verdict == expected, case
        print(f"⚖️  {case!r:36} -> {'ACQUITTED (palindrome)' if verdict else 'GUILTY (not a palindrome)'}")
    print("All cases closed. Court is adjourned. 🕊️")
