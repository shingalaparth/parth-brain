"""English version of the round 3 video (Anushri, same voice as the Hindi one)."""
from engine import *
from en_convert import convert
import specs as H


def a23():
    chunks = ["Buying curtains and the *size* never fits?", "Order direct from the *manufacturer*,", "and there is no *size* problem,",
              "and no retailer or showroom *price* hassle.", "Pardewale makes its *own* curtains.", "Pick the *design*",
              "and *fabric* you like,", "tell us your", "window *size*,", "and we make them to your *measurements*",
              "and *deliver* them to your home.", "No ready-made size *compromise*.", "No running around *showrooms*!",
              "Order your *custom curtains*", "direct from the *manufacturer*,", "at Pardewale dot in!"]
    starts = [0.16, 2.72, 4.72, 6.48, 9.44, 11.92, 12.64, 13.92, 14.48, 15.36, 17.28, 19.04, 20.96, 22.96, 24.6, 26.12]
    spec = convert(H.a2_3(), chunks[:15], starts, 25.77, "PW-A2-V3-direct-manufacturer-EN", "A2-3-en",
                   (H.pdf(20), "Order your custom curtains", "direct from the manufacturer"),
                   chips={"Aapka size": "Your size", "Showroom ke chakkar": "Showroom runs"}, marks={"*Chhota!*": "*Too short!*"})
    return spec


SPECS = {"en23": a23}
