---
id: 3ace0e8b-02a6-47d0-be9d-f354195cc568
title: "Diorin Meta Uploader local page"
type: execution
summary: "Local page (D:\\Diorin Meta Uploader, localhost:8768) that saves dropped ad videos into Meta-Uploads for upload to the Diorin Meta account; built 2026-12-12, step 2 blocked by Meta upload tool rollout."
area: diorin
up: "[[Diorin execution|Diorin — Execution]]"
status: active
created: "2026-12-12"
updated: "2026-12-12"
visibility: private
---
Up: [[Diorin execution|Diorin — Execution]]

# Diorin Meta Uploader local page

Claims: label each one owner-confirmed · measured · reported · interpretation · hypothesis.

**What Parth asked (owner-confirmed, 2026-12-12):** a local page "Diorin Meta Uploader" where he drops ad videos and images; they are saved in a `Meta-Uploads` folder; when he types "upload" in the chat, Claude uploads every file there to the media library of the Meta ad account **Diorin `25809647898640333`** (business Diorin.official), never Pardewale (`489915458806587`). No ad, campaign or budget is created or changed. The page never asks for a Meta password or token.

## Where it is (measured)
- Code: `D:\Diorin Meta Uploader\` — `server.py` (Python standard library, 127.0.0.1:8768 only), `index.html` (no outside scripts or fonts), `start.bat` (starts the server and opens http://localhost:8768). Saved files: `D:\Diorin Meta Uploader\Meta-Uploads\`.
- Rules in the server: only mp4, mov, jpg, jpeg, png, gif up to 500 MB; Host and Origin must be localhost:8768 or 127.0.0.1:8768; folder parts are stripped from names; it never overwrites (adds -2, -3); the first bytes must match the file type.
- Tests run 2026-12-12 (measured): page 200; save 201; same name saved as `-2`; `../../sub\` stripped; `.exe` 400; fake PNG 400; wrong Host 403; wrong Origin 403; over 500 MB 413. Test files removed afterwards. The page was rendered and checked in the app browser; the drop itself was tested over HTTP, not by dragging.
- Started 2026-12-12 as a hidden background process (log `server.log`); after a restart of the PC run `start.bat`.

## Step 2 status
- 2026-12-12 (measured): Parth dropped all 13 videos from `D:\Diorin Meta Upload` (sizes match the originals byte for byte).
- Meta Ads connector `ads_create_upload_url` refused 3 times on 2026-12-12: "tool is new and is being gradually rolled out". So the upload to Meta is **not done**.
- Other routes checked the same day are in Claude's memory note on Diorin upload routes. In short, Pipeboard can do it only if Diorin is turned on there, which uses the last free slot until 9 Jan 2027 and needs Parth's OK. Chrome uploads stop at 10 MB. Parth can upload by hand in Ads Manager → Media library from the `Meta-Uploads` folder.
- Pre-upload review of the 13 videos (same day, in chat): 7 ready, 3 to fix (Kurti dark flashes at 6.2 s and 11.1 s, Married 4 "sone jaisa", Diorin 2 free-gift line and Raakhi/Navratri), 3 on hold (Avatar 4, Status Girl parked by Mehul). Parth chose to upload all 13 to the library anyway (not to any campaign).

## Next
Retry `ads_create_upload_url` in a later session; when it works, upload, finalize, wait for `ready`, and add a table of file name → video ID here.
