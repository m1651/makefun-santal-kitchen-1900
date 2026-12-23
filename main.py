import os

TEXT = """Santal 33 at the Kitchen Table - beginner recipe inspired by its notes, 100 g batch
With a 0.1 g scale, weigh into a clean amber spray bottle:
72.0 g perfumer's alcohol
9.0 g sandalwood oil
5.0 g ambrox (ambroxan), 10% in alcohol
4.0 g cedar (cedarwood) oil
3.0 g iris (orris) butter, 10% in alcohol
2.5 g leather accord, 10% in alcohol
2.0 g cardamom oil, 10% in alcohol
1.5 g papyrus (cypriol) oil, 10% in alcohol
1.0 g violet leaf absolute, 10% in alcohol
Total: 100.0 g.

1. Add alcohol first, then each ingredient, taring the scale between additions.
2. Cap and swirl gently until clear.
3. Macerate in a cool, dark cupboard: cure 4 weeks, swirling daily in week 1, then weekly.
4. Rest 2 days, then spray: cardamom and violet lift first, then sandalwood, iris, leather and ambrox.

Patch-test warning: dab a little on the inner elbow and wait 24 hours before wider use; stop if redness or itching appears. Keep from eyes, broken skin and flames, and check suppliers' skin-use limits.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
