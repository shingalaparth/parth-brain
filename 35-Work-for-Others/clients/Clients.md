---
id: f5da2dff-bdf2-45f1-8475-2bef1d946816
title: Clients
type: index
summary: Paid client jobs and freelance delivery (relationship client), one folder each, inside Work for Others.
status: active
created: 2026-11-18
updated: 2026-11-18
visibility: private
---
Up: [[35-Work-for-Others/Work for Others|Work for Others]]

# Clients

**Only Parth's OWN personal freelance clients** (like Trivara), with one folder each. **A client of a venture does not go here**: it has its own folder in that venture, for example [[MLabs Growth clients]] (Parth 2026-12-15). A business where I have an ongoing role (like Diorin) sits one level up, in [[35-Work-for-Others/Work for Others|Work for Others]].

![[90-System/views/Businesses.base#Clients]]

## Adding
- **New personal client** (not a client of a venture): `python 90-System/tools/add.py new business "Client Name" --relationship client --of me --role "Website build"`. This creates `35-Work-for-Others/clients/client-name/` with its business card and hot note.
- Notes about it: `add.py new note "…" --business client-name --section evidence` (or context / strategy / execution).
