"""One list of every episode: number, note name, source transcript file(s)."""
import pathlib
KB = pathlib.Path(__file__).resolve().parent.parent
SRC = KB.parent / "transcripts of podcast"
NOTES = KB / "02-Podcast-Reconstructions"
TRANS = KB / "04-Transcripts"
# id: (note name, source file starts with)
EP = {
 "01": ("01 Walker 1 — The Biology of Sleep & Your Unique Sleep Needs", "Dr. Matt Walker The Biology of Sleep"),
 "02": ("02 Walker 2 — Protocols to Improve Your Sleep", "Dr. Matt Walker Protocols to Improve"),
 "03": ("03 Walker 3 — How to Structure Your Sleep, Use Naps & Time Caffeine", "Dr. Matt Walker How to Structure"),
 "04": ("04 Walker 4 — Using Sleep to Improve Learning, Creativity & Memory", "Dr. Matt Walker Using Sleep"),
 "05": ("05 Walker 5 — Improve Sleep to Boost Mood & Emotional Regulation", "Dr. Matt Walker Improve Sleep"),
 "06": ("06 Walker 6 — The Science of Dreams, Nightmares & Lucid Dreaming", "Dr. Matt Walker The Science of Dreams"),
 "07a": ("07 NSDR — The Non-Sleep Deep Rest Protocols (10, 20 & 30 min)", "10 Minute Non-Sleep"),
 "07b": ("07 NSDR — The Non-Sleep Deep Rest Protocols (10, 20 & 30 min)", "20 Minute Non-Sleep"),
 "07c": ("07 NSDR — The Non-Sleep Deep Rest Protocols (10, 20 & 30 min)", "30 Minute Non-Sleep"),
 "08": ("08 Conti 1 — How to Understand & Assess Your Mental Health", "Dr. Paul Conti How to Understand"),
 "09": ("09 Conti 2 — How to Improve Your Mental Health", "Dr. Paul Conti How to Improve"),
 "10": ("10 Conti Solo — Therapy, Treating Trauma & Other Life Challenges", "Dr. Paul Conti Therapy"),
 "11": ("11 Conti 4 — Tools and Protocols for Mental Health (True Self-Care)", "Dr. Paul Conti Tools"),
 "12": ("12 Huberman — Erasing Fears & Traumas", "Erasing Fears"),
 "13": ("13 Carrión — How to Heal From PTSD", "How to Heal From Post"),
 "14": ("14 Huberman — Understanding & Conquering Depression", "Understanding & Conquering"),
 "15": ("15 Huberman — The Science & Treatment of OCD", "The Science & Treatment of Obsessive"),
 "16": ("16 Huberman — Healthy Eating & Eating Disorders", "Healthy Eating"),
 "17": ("17 Halpern — Compulsive Eating & Behaviors", "Biology & Treatments for Compulsive"),
 "18": ("18 Palmer 1 — Diet & Nutrition for Mental Health", "Diet & Nutrition"),
 "19": ("19 Palmer 2 — Transform Your Mental Health With Diet & Lifestyle", "Transform Your Mental"),
 "20": ("20 Deisseroth — Understanding & Healing the Mind", "Dr. Karl Deisseroth"),
 "20b": ("20 Deisseroth — Understanding & Healing the Mind", "Essentials Understanding"),
 "21": ("21 Carhart-Harris — The Science of Psychedelics for Mental Health", "Dr. Robin Carhart"),
 "22": ("22 Huberman — How Psilocybin Can Rewire Our Brain", "How Psilocybin"),
 "23": ("23 Huberman — The Science of MDMA", "The Science of MDMA"),
 "24": ("24 Johnson — Psychedelics for Treating Mental Disorders", "Psychedelics for Treating"),
 "25": ("25 Williams — Psychedelics & Neurostimulation for Brain Rewiring", "Psychedelics & Neurostimulation"),
 "26": ("26 Perel — Healthy Romantic Relationships", "How to Find, Build"),
 "27": ("27 Huberman — Controlling Your Dopamine", "tactiq-free-transcript-QmOF0crdyRU"),
 "28": ("28 Huberman — ADHD & How Anyone Can Improve Their Focus", "tactiq-free-transcript-hFL6qRIJZ_Y"),
 "29": ("29 Galpin — How to Build Strength, Muscle Size & Endurance", "tactiq-free-transcript-IAnhFUUCq6c"),
 "30": ("30 Greene — Finding & Achieving Your Unique Purpose", "tactiq-free-transcript-50BZQRT1dAg"),
 "31": ("31 Goggins — How to Build Immense Inner Strength", "tactiq-free-transcript-nDLb8_wgX50"),
}
DUPLICATE = "tactiq-free-transcript-tLRCS48Ens4"  # second transcription of 08
def source(i):
    m = [f for f in SRC.glob("*.txt") if f.name.startswith(EP[i][1])]
    assert len(m) == 1, (i, m)
    return m[0]
def transcript(i):
    return next(TRANS.glob(f"T{i} *.md"))
def note(i):
    return NOTES / (EP[i][0] + ".md")
