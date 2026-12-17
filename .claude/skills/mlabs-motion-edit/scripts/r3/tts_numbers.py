"""Numbers in text sent to ElevenLabs (Parth 2026-12-15, R3: "30-minute call" came out as Hindi "tees ..."; he wants "thirty-minute", "thirteen din").
Rule: no digits and no Hindi number words (saat, tees, terah ...) in a TTS prompt. Spell the number as English words. Captions on screen keep digits.
Use:  from tts_numbers import spell_numbers, check_tts
      prompt = check_tts(spell_numbers("Book your free 30-minute call today"))   # -> "... thirty-minute call ..."
Idiom words like "ek hi" stay. Brand and unit words: follow the business skill (Diorin: "Dee-orin", "ay-teen karat")."""
import re
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
def int_words(n):
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ("-" + ONES[n % 10] if n % 10 else "")
    if n < 1000: return ONES[n // 100] + " hundred" + (" " + int_words(n % 100) if n % 100 else "")
    if n < 1_000_000: return int_words(n // 1000) + " thousand" + (" " + int_words(n % 1000) if n % 1000 else "")
    return int_words(n // 1_000_000) + " million" + (" " + int_words(n % 1_000_000) if n % 1_000_000 else "")
def spell_numbers(text):
    text = re.sub(r"(\d+)\.(\d+)", lambda m: int_words(int(m.group(1))) + " point " + " ".join(ONES[int(c)] for c in m.group(2)), text)
    text = re.sub(r"\d[\d,]*", lambda m: int_words(int(m.group().replace(",", ""))), text)
    return text.replace("%", " percent")
HINDI_NUMBER_WORDS = "teen char paanch chhe saat aath nau das gyarah barah terah chaudah pandrah solah satrah atharah unnis bees ikkis tees chalis pachas saath sattar assi nabbe sau hazaar lakh crore".split()
def check_tts(text):
    if re.search(r"\d", text): raise ValueError("digit in TTS text: " + text)
    bad = [w for w in re.findall(r"[A-Za-z]+", text.lower()) if w in HINDI_NUMBER_WORDS]
    if bad: raise ValueError("Hindi number word(s) %s in TTS text, write the English number: %s" % (bad, text))
    return text
if __name__ == "__main__":
    for t in ("Book your free 30-minute call today.", "13 din ka plan", "4.5+ rating, 1,500 orders", "Saat creative ideas."):
        try: print(check_tts(spell_numbers(t)))
        except ValueError as e: print("BLOCKED:", e)
