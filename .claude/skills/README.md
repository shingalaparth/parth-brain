# Skills in Parth's brain

This is the **one real skill folder**. Claude Code reads it here. Codex reads `.agents/skills/`, which is a Windows junction to this same folder.

- **What each skill does, which business it is for, where it came from:** `50-How-To/ai-skills.md` (open it in Obsidian; rebuilt by the tool)
- **Where it came from and its fingerprint:** `90-System/skills-registry.csv`
- **Tool:** `python 90-System/tools/skills.py status | copy <skill> | record <skill> | list`

Rules: copy from Mehul's brain only with `skills.py copy` (Mehul's brain is read-only). After you edit or create a skill, run `skills.py record <skill>`. Name new skills `<business>-<name>`.
