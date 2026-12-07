"""Write the Lock-3 production formula to /output/entry.txt."""

LINES = [
    "LOCK-3 PRODUCTION FORMULA",
    "1 SHEET: Nano Banana Milo sheet+expressions, verbatim lock 'small orange tabby, oversized green eyes, blue knitted scarf, Pixar-style 3D, soft warm light'; save hero ref+seed 4217+palette; paste lock unchanged.",
    "2 TEMPLATE: [hero ref]+[lock]+[single action]+[single camera move]+'9:16 1080x1920 24fps, gentle rain, smooth slow dolly'; negative 'scarf/eye change, extra limbs, flicker, text'.",
    "3 VIDEO: Kling Elements/Veo image-to-video, ref strength 0.8, creativity 0.25, 5s/scene, seed 4217; last frame chains to next first frame. QC: overlay sheet per cut; drift=regen same seed, change only action.",
    "4 SOUND: ElevenLabs one Milo voice ID; one piano motif/key/tempo; rain -18dB ducked -6dB under meow; reuse stems.",
    "5 MILO: S1 walks wet lane, lantern unlit. S2 lantern blooms gold, rain turns to sparkles. S3 shares glow with friends under one big umbrella.",
    "6 FINISH: upscale, color-match hero ref, export H.264, check scarf+eyes. Same ref+seed+voice+look reruns tomorrow.",
]


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write("\n".join(LINES) + "\n")


if __name__ == "__main__":
    main()
