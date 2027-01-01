# Plan for Issue 1

Ask the agent for a plan like this one, and approve it, before it changes any code.

**Prompt:** *Read AGENTS.md and worklog/1-ISSUE.md. Write characterization tests for the code you'll touch, and run them. Then give me a plan. Don't change the app yet.*

1. **Pin down the old behavior.** `shopping_list` adds amounts only if both the name and the unit match. Add `tests/test_characterization.py`, with tests for counted items, weights, names, sort order, and the printed list. Commit.
2. **Add a table of volume units** to `shopping.py`, in teaspoons: tsp is 1, tbsp is 3, and cup is 48.
3. **Group by kind of unit.** In `shopping_list`, all the volume units share one group. Any other unit is its own group, as it is now.
4. **Choose the unit to show.** Use the largest volume unit in the group. Round only when units were mixed, so that amounts in one unit don't change.
5. **Add tests** for each acceptance criterion. Run the tests and the linter. Commit.

**Won't change:** the data file, the command line, or how names are matched.
