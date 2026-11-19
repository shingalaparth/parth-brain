---
id: 0a38de82-99d5-4dd2-ac84-ae2c8e409f8e
title: Courses
type: index
summary: Every course and program Parth takes, one folder per provider and one per course (Landmark → Forum, Advanced Course, ...).
status: active
created: 2026-11-19
updated: 2026-11-19
visibility: private
---
Up: [[60-Learning/Learning|Learning]]

# Courses

**One folder per provider, one folder per course inside it.** For example: `courses/landmark/forum/The Landmark Forum.md`. A course's notes, handouts and extra notes go in its own folder.

![[90-System/views/Courses.base]]

## Adding a course
`python 90-System/tools/add.py new course "The Landmark Advanced Course" --provider landmark --state enrolled`
- `course_state`: `planned` · `enrolled` · `attending` · `completed` · `dropped`
- The provider folder and its note are created on first use.
- Money for a course: record who paid, and any loan, in [[20-Goals/money-scoreboard|the money scoreboard]].
