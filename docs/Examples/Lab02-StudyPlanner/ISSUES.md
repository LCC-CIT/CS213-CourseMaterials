# Issues for the Study Planner

Copy these into the **Issues** tab of your own repository, one issue each, so that you can link a branch and a pull request to the one you fix. Lab 2 asks you to fix at least one of the first four. The rest are for practice or for a second agent working in a separate `git worktree`.

## 1. An assignment due today is listed as late

**Type:** bug

`planner late` lists an assignment as late on the day it's due. For example, an assignment due 2027-01-21 shows as late at 9:00 AM on Jan. 21.

**Expected:** an assignment is late only after its due date has passed.

**Acceptance criteria:**

- An assignment due today is not in `planner late`.
- An assignment due yesterday that isn't done is in `planner late`.
- A test covers both cases.

## 2. "Points remaining" counts finished assignments

**Type:** bug

`planner summary` adds up the points of every assignment, including the ones that are done.

**Expected:** only assignments that aren't done count toward the points remaining.

**Acceptance criteria:**

- With one 40-point assignment done and one 10-point assignment not done, the summary says `Points remaining: 10`.
- A test covers this.

## 3. Add a command to mark an assignment done

**Type:** feature

There's no way to mark an assignment done from the command line.

**Acceptance criteria:**

- `planner done "Lab 2"` marks the assignment with that title done and saves the file.
- If no assignment has that title, it says so and changes nothing.
- If more than one assignment has that title, it asks for the course, for example `planner done "Lab 2" --course "CS 213"`.
- `planner week` leaves out assignments that are done.
- Tests cover the new behavior.

## 4. Titles with accented letters or emoji break on Windows

**Type:** bug

On Windows, adding an assignment named `Résumé draft` and then listing it can show the wrong characters, or fail with a `UnicodeDecodeError`.

**Expected:** the data file is always read and written as UTF-8, on every operating system.

**Acceptance criteria:**

- `storage.load` and `storage.save` open the file with `encoding="utf-8"`.
- A test saves and loads a title with accented letters and an emoji.

## 5. Dates are parsed in two places

**Type:** refactoring

`cli.cmd_add` has its own date parsing, separate from `storage.parse_date`, and it gives a confusing error for a bad date.

**Acceptance criteria:**

- `cmd_add` uses `storage.parse_date`.
- A bad date prints `Can't read the date ...` and exits with a non-zero status, without a traceback.
- The existing tests still pass.

## 6. Export assignments to a calendar file

**Type:** feature

**Acceptance criteria:**

- `planner export assignments.ics` writes an iCalendar file with one all-day event for each assignment that isn't done.
- The file can be imported into Google Calendar or Outlook.
- A test checks the file's contents.

## 7. There are no tests for storage or the CLI

**Type:** testing

**Acceptance criteria:**

- Tests for `storage.load`, `storage.save`, and `storage.parse_date`, using a temporary file.
- At least one test runs `cli.main` with arguments and checks what it prints.
