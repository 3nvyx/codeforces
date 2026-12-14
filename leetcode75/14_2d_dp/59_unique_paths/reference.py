class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # row[c] = number of paths to column c of the current grid row.
        # In the top row every cell has exactly one path (keep moving right).
        row = [1] * n
        for _ in range(1, m):
            for c in range(1, n):
                # Before the update row[c] is the count for the cell above;
                # row[c - 1] was already updated and is the cell to the left.
                row[c] += row[c - 1]
        return row[-1]
