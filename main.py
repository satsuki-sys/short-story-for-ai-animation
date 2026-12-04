#!/usr/bin/env python3
"""Write one short story to /output/entry.txt.

Competition: u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6
("Cerita Pendek Terbaik untuk Animasi AI"). Deterministic, stdlib only,
no network. The story is a complete short story in English, under
1000 characters, written to be turned into an AI animation.
"""

import os

STORY = (
    "Every night at 3 a.m., the service elevator in the Meridian Tower forgets "
    "which way is up. It slides sideways instead, through plaster and pipes, "
    "and opens into strangers' flats. Tomas, the night caretaker, gave up "
    "reporting it years ago. Now he rides it with his toolbox. He tightens a "
    "leaking tap in 14B. He straightens the crooked wedding photo in 9C. He "
    "leaves a boiled egg on the sill in 7A, where the old woman always forgets "
    "breakfast. Nobody ever sees him. Last Tuesday the doors opened on his own "
    "flat, ten years younger: his wife asleep in their bed, his daughter's "
    "small shoes still by the door. He stood there with his wrench and "
    "understood at last. The building was not broken. It was showing him every "
    "life he had quietly kept running, and the one he had walked out of. He "
    "stepped inside, set the table for three, and stayed for breakfast."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
