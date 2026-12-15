---
id: 048ecf21-1dbc-42a6-8a8f-260412fdbb92
title: Work for Others
type: index
summary: Other people's businesses — where Parth works (Diorin), paid client jobs in clients/ (Trivara), and free work for friends and family in samaj-seva/. Parth's own ventures are in 30-Ventures.
status: active
created: 2026-11-18
updated: 2026-12-04
visibility: private
---
Up: [[MAP|Map]]

# Work for Others

**Businesses that belong to someone else.** My own businesses are in [[30-Ventures/Ventures|Ventures]].

| Where | What | `relationship` |
|---|---|---|
| `35-Work-for-Others/<business>/` | A business where I have a role, for example [[35-Work-for-Others/diorin/Diorin|Diorin]] | `work-for` |
| `35-Work-for-Others/clients/<client>/` | My own personal paid job or freelance delivery: [[35-Work-for-Others/clients/Clients|Clients]] | `client` |
| `35-Work-for-Others/samaj-seva/` | **Free** work for friends, their families and others: [[35-Work-for-Others/samaj-seva/Samaj Seva|Samaj Seva]]. One folder per person, each job a project inside it | `work-for` |

Every folder here has the same layout as a venture: `<Name>.md`, `<Name> hot.md`, `context/`, `evidence/`, `strategy/`, `execution/`. The checker makes sure `work-for` businesses sit here and `client` ones sit in `clients/`.

![[90-System/views/Businesses.base#Work for others]]

## Adding, stopping
- **A business I work for:** `python 90-System/tools/add.py new business "Name" --relationship work-for --role "Content and Tech Head"`. It goes into `35-Work-for-Others/<name>/`.
- **A personal freelance client** (a client of MLabs or HiveBundles goes in that venture's `clients/` folder: `--of mlabs-growth`): `python 90-System/tools/add.py new business "Client Name" --relationship client --of me --role "Website build"`. It goes into `35-Work-for-Others/clients/<name>/`.
- **Tasks** use `--area <folder name>`, the same as for ventures.
- **When the work ends:** set `stage: closed` and write the result. Finished for good → move the folder to `99-Archive/`.
- **Money:** a salary or a client's pay goes in [[20-Goals/money-scoreboard|the money scoreboard]].
