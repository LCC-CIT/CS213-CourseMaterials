# Review of the Change for Issue 1

Ask for the review in a fresh session, or use a different agent, so that the reviewer didn't write the code. Then decide which findings matter. This table is an example of that second step.

**Prompt:** *Review the changes on this branch against worklog/1-ISSUE.md. Look for wrong totals, missing tests, and changes the issue didn't ask for. Don't change any files.*

| Finding | Decision | Reason |
| --- | --- | --- |
| A very small amount can disappear. 1 cup plus 1/8 tsp is shown as 1 cup. | Accept as it is | The issue asks for two decimal places. |
| Amounts in a single unit aren't rounded, so adding 0.1 and 0.2 could show a long decimal. | False positive | `format_ingredient` prints with `:g`, which shows 0.3. |
| A unit typed as `Tbsp` isn't recognized as a tablespoon. | Outside this change | It was true before, too. Open a new issue. |
| `--servings 0` makes a list where every amount is 0. | Outside this change | Open a new issue. |
| No test mixes all three volume units. | Fixed | Added `test_all_three_volume_units_are_combined`. |
