# Issue 1: The shopping list shows the same ingredient twice

**Type:** bug

If two recipes measure an ingredient in different units, the list has a line for each unit:

```
> recipes Pancakes Biscuits
9 tbsp butter
1 egg
3.5 cup flour
2 cup milk
1 tbsp sugar
1 tsp sugar
```

**Expected:** teaspoons, tablespoons, and cups of the same ingredient are added together.

**Acceptance criteria:**

- 1 tbsp and 1 tsp of sugar are listed as `1.33 tbsp sugar`.
- The total uses the largest unit that the recipes used for that ingredient, rounded to two decimal places.
- If the recipes all use the same unit, nothing changes.
- Weights, such as grams, and items that you count, such as eggs, stay on their own lines.
- Tests cover the new behavior, and the characterization tests still pass.
