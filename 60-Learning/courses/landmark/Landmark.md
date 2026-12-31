---
id: 42a85936-065e-4306-919b-be2ca6084533
title: "Landmark"
type: index
summary: "Landmark: the international personal-development company. My path: the Forum (done Oct 2026), the seminar series next, the Advanced Course and a leadership program later."
status: active
created: "2026-11-19"
updated: 2026-12-31
visibility: private
---
Up: [[60-Learning/courses/Courses|Courses]]

# Landmark

**Landmark** is an international company that runs personal-development programs. Its courses are about transformation: disconnecting from the past and creating a new future.

## My path
| Step | Course | State |
|---|---|---|
| 1 | [[60-Learning/courses/landmark/forum/The Landmark Forum|the Landmark Forum]] | **completed**, 23–25 Oct 2026 |
| 2 | [[Landmark Commitment Seminar\|Landmark Commitment Seminar]] (10 sessions on commitment and integrity, after the Forum) | **attending**: transcripts and notes saved for Seminar 4 (2026-12-09) and Seminar 6 (2026-12-30); session on 2026-11-19, 8–10 pm ([[10-Me/journal/2026/2026-11/2026-11-19\|19 Nov journal]]); seminar 3 on 2026-12-02 ([[10-Me/journal/2026/2026-12/2026-12-02\|2 Dec journal]]) |
| 3 | The Landmark Advanced Course | planned (my interest; not booked) |
| 4 | A leadership program | planned (my interest; not booked) |

Each course gets its own folder here when I start it: `python 90-System/tools/add.py new course "Name" --provider landmark`.

## How I use Landmark in my life
- **The ideas:** [[60-Learning/courses/landmark/forum/distinctions|the distinctions]], in my own words.
- **Every night:** the journal's Landmark check ([[10-Me/journal/Journal|Journal]]) catches the stories, rackets and filters that ran that day.
- **My patterns:** [[10-Me/patterns/Patterns|the pattern library]] and [[10-Me/patterns/identity-map|identity map]].

## Courses here (automatic)
```base
filters:
  and:
    - file.inFolder("60-Learning/courses/landmark")
    - 'type == "course"'
views:
  - type: table
    name: Landmark courses
    order:
      - title
      - course_state
      - started
      - finished
      - cost
```
