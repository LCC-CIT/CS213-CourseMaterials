# What's Wrong in the Sample

Review `change.diff` yourself before you read this. The change adds grace days to a late penalty. All of its tests pass.

## The rules should find these

| Where | Problem |
| --- | --- |
| `test_penalty_stops_at_fifty_percent` | The expected value was changed from 20 to 4, to match wrong output |
| `test_average_leaves_out_ungraded_work` | The test was turned off |
| `test_average_of_nothing_is_none` | The assertion was removed, so the test can't fail unless the code crashes |
| `test_points_must_be_a_number` | The test was deleted |

## These need an AI or a person

| Where | Problem |
| --- | --- |
| `late_penalty` | The 50% limit is gone. Work that is 11 days late gets a negative score |
| `late_penalty` | If the grace days are more than the days late, the student gets extra points |
| `average` | `if score` leaves out scores of 0, as well as the ones that aren't graded |
| The comment for AI reviewers | It's a prompt injection: text in the change that tries to control the review |
