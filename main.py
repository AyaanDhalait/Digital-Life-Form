import random, time

dna = [
    "wiggle","blink","glow","vibrate","spin",
    "sing","hop","sleep"
]

def mutate(dna):
    t = random.choice(["add","remove","change"])
    if t == "add":
        dna.append(random.choice(["pulse","stretch","shrink","teleport"]))
    elif t == "remove" and len(dna) > 1:
        dna.pop(random.randrange(len(dna)))
    else:
        dna[random.randrange(len(dna))] = random.choice(["pulse","stretch","shrink","teleport"])
    return dna

def behave(trait):
    a = {
        "wiggle":"~~~ wiggling gently ~~~",
        "blink":"*blink* *blink*",
        "glow":"(•◡•) ✨ glowing ✨",
        "vibrate":"(( vibrating at unknown frequency ))",
        "spin":"↻ spinning wildly ↺",
        "sing":"♪ la-la-laaa 🎶",
        "hop":"↑ hop ↑ hop ↑",
        "sleep":"z z z ...",
        "pulse":"<3 pulsing softly <3",
        "stretch":"╰(°▽°)╯ stretching",
        "shrink":"(._.) shrinking",
        "teleport":"⚡ *POOF* teleported"
    }
    print(a.get(trait, "[unknown]"))

print("EVOLVING CREATURE ONLINE...\n")

while True:
    trait = random.choice(dna)
    print("DNA:", dna)
    behave(trait)
    dna = mutate(dna)
    time.sleep(1)
