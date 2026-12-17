# R3 tools (2026-12-15)
Made for the R3 reel (two AIs, same prompt). Paths inside point at the R3 folder on D: and at the scratch folder of that session; change them for a new reel.
- `../r3_build.py` composes the reel (hook on camera, screen-recording panels, blur boxes, highlights, captions, bee ending). `test T1 T2..` writes check frames, `render` writes the picture.
- `audio_r3.py` cleans the ElevenLabs voice at 60%, fits the hook to the real clip's speech rhythm (per-phrase tempo and shift by envelope match) and shortens long pauses. `mix_r3.py` mixes and loudnorms to -14 LUFS.
- `mouth_r3.py` measures mouth opening per frame (mediapipe face mesh). Weak when hands cover the mouth.
- `ocr.ps1` reads text from images with Windows' built-in OCR (no install). `check_ocr.py` samples a rendered video at 4 fps and lists digit, price, percent and hash tokens. OCR misreads the rupee sign, so it is a check, not proof: also look at the frames.
