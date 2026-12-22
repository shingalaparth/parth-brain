"""English versions of the four round 2 videos (Anushri for A2, Gauri for A3). Chunk starts are the English voice's word times."""
from engine import *
from en_convert import convert
import specs as H


def a21():
    chunks = ["Want to change your home's *look*?", "No need to change the *whole house*.", "Just *curtains* are enough.",
              "Every curtain at Pardewale,", "in your *window's*", "*exact size*.", "Any *width*, any *height*.",
              "Every size, made to *suit* your home.", "And the price is *affordable* too.", "For your window size,", "see the *price*."]
    starts = [0.16, 2.0, 4.0, 5.6, 7.6, 8.64, 9.76, 11.44, 14.027, 15.84, 17.12]
    return convert(H.a2_1(), chunks, starts, 18.08, "PW-A2-V1-new-look-EN", "A2-1-en", (photo(12), "See the price for", "your window size"))


def a22():
    chunks = ["For curtains,", "no need to spend *so much!*", "*Beautiful* curtains at Pardewale,", "at surprisingly *affordable* prices.",
              "And the best part?", "These are not *ready-made*,", "they are made in your *exact size*.", "Any *width*, any *height*.",
              "See our *customers'* homes.", "A *premium look*, for less.", "No need to *blow* your budget.",
              "Choose your window *size*,", "and see the *price*."]
    starts = [0.089, 1.129, 3.129, 5.369, 7.769, 9.049, 10.409, 12.809, 14.569, 16.049, 18.169, 19.889, 21.169]
    return convert(H.a2_2(), chunks, starts, 22.249, "PW-A2-V2-budget-EN", "A2-2-en", (photo(10), "See the price for your", "whole window"))


def a31():
    chunks = ["Sunday morning, it's a *holiday*,", "you don't have to wake up *early*.", "But the *sun* wakes you up!",
              "Sunlight right on your *bed*?", "Getting good sleep is *hard*.", "*Blackout curtains* at Pardewale",
              "help *block* the light from outside,", "made to your window's *exact size*.", "See *blackout curtains*", "at *pardewale.in*."]
    starts = [0.0, 2.125, 4.725, 6.966, 9.59, 12.028, 14.269, 16.893, 19.574, 20.817]
    spec = convert(H.a3_1(), chunks, starts, 22.756, "PW-A3-V1-sunday-sun-EN", "A3-1-en", (photo(17), "See blackout curtains", "for your bedroom"))
    caps = list(spec["captions"])
    caps[1] = caps[1][:3] + ({"px": 70, "y": 700},)  # two lines: keep it above her face
    spec["captions"] = caps
    return spec


def a32():
    chunks = ["Sometimes you want *sunlight*,", "sometimes *soft* light,", "and sometimes *privacy!*",
              "You don't *have to* open the curtain every time.", "*Zebra blinds*: two layers of alternating strips.",
              "Just adjust the *chain*.", "Look, *full light*.", "Now *half light*.", "And now *privacy*.",
              "One blind, full *control*.", "Get it made in your *window size*.", "See it at *pardewale.in*."]
    starts = [0.0, 1.753, 3.216, 5.12, 7.732, 11.714, 13.572, 15.198, 16.788, 18.611, 21.42, 23.696]
    return convert(H.a3_2(), chunks, starts, 25.867, "PW-A3-V2-zebra-light-EN", "A3-2-en", (photo(26), "Get it made in", "your window size"))


SPECS = {"en21": a21, "en22": a22, "en31": a31, "en32": a32}
