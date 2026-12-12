"""Write an original home perfume recipe inspired by published BR540 notes."""

import os


def build_entry():
    paragraphs = [
        (
            "Original DIY, inspired by Baccarat Rouge 540's published "
            "notes, not the house formula. 50.00g, 20%, 100ml bottle."
        ),
        (
            "Concentrate 10.00g, perfumery shop, 0.01g scale; "
            "% of concentrate. Top: safraleine=saffron 0.70g "
            "7%, hedione=jasmine glow 2.40g 24%, jasmine abs. 0.30g 3%. "
            "Heart: amberwood 1.60g 16%, cetalox=ambergris 0.50g 5%. Base: "
            "fir balsam abs. 0.40g 4%, cedarwood 0.80g 8%, ethyl "
            "maltol=sugar cane 0.40g 4%, ambroxan 2.60g 26%, "
            "evernyl=oakmoss 0.30g 3%."
        ),
        (
            "1) Warm fir balsam. 2) Dissolve ambroxan + ethyl maltol "
            "in 12.00g warm 96% alcohol till clear. 3) Add fir balsam, "
            "amberwood, cetalox, cedarwood, evernyl, hedione, jasmine, "
            "then safraleine last, cap, shake 30s. 4) Macerate 21 days dark, "
            "shake daily. 5) Add 28.00g alcohol, 40.00g total alcohol + "
            "10.00g concentrate = 50.00g at 20%, rest 14 days. 2h blotter: "
            "sweet saffron on amberwood, no raw alcohol, harsh sugar, "
            "rest longer."
        ),
        (
            "Patch-test 48h. 1-2 sprays, do not rub. Store labelled, "
            "upright, cool, dark. Flammable; ventilate, no flame."
        ),
    ]
    return "\n\n".join(paragraphs) + "\n"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(build_entry())


if __name__ == "__main__":
    main()
