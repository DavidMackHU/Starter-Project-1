"""
Boggle Solver
Author: David Mack
SID: @03123869

Implements a Boggle solver with:
- Class Boggle(grid, dictionary)
- setGrid, setDictionary, getSolution, solution (alias)
- DFS over 8 directions, no cell reuse
- Special tiles ('Qu', 'St', 'Ie') treated as two letters
- Case-insensitive via internal UPPERCASE normalization
- Prefix pruning for performance on larger boards
"""

class Boggle:
    # ---------------------------
    # Constructor
    # ---------------------------
    def __init__(self, grid, dictionary):
        # Normalize inputs
        self.grid = self._normalize_grid(grid)
        self.dictionary = self._normalize_dict(dictionary)

        # Derived state
        self.rows = len(self.grid)
        self.cols = len(self.grid[0]) if self.rows > 0 else 0

        # Build prefix set for pruning
        self.prefixes = self._build_prefixes(self.dictionary)

        # Storage for solutions (set to avoid dupes)
        self.solution_set = set()

    # ---------------------------
    # Public API (getters/setters)
    # ---------------------------
    def setGrid(self, grid):
        self.grid = self._normalize_grid(grid)
        self.rows = len(self.grid)
        self.cols = len(self.grid[0]) if self.rows > 0 else 0

    def setDictionary(self, dictionary):
        self.dictionary = self._normalize_dict(dictionary)
        self.prefixes = self._build_prefixes(self.dictionary)

    def getSolution(self):
        """Compute and return a sorted list of found words."""
        self._solve()
        return sorted(self.solution_set)

    # Some autograders call solution(); keep as alias.
    def solution(self):
        return self.getSolution()

    # ---------------------------
    # Internal normalization helpers
    # ---------------------------
    def _normalize_grid(self, grid):
        """
        Convert all tiles to uppercase strings.
        Handles special tiles like 'Qu', 'St', 'Ie' by simply uppercasing
        (-> 'QU', 'ST', 'IE'), which still count as two letters.
        """
        norm = []
        for row in grid or []:
            norm.append([str(cell).upper() for cell in row])
        return norm

    def _normalize_dict(self, dictionary):
        """Uppercase all dictionary words and store in a set."""
        return set([str(w).upper() for w in (dictionary or [])])

    def _build_prefixes(self, words):
        """Create a set of all prefixes from the dictionary for pruning."""
        pref = set()
        for w in words:
            # Add all proper prefixes; also include the full word so we can continue after matches
            for i in range(1, len(w) + 1):
                pref.add(w[:i])
        return pref

    # ---------------------------
    # Core solver
    # ---------------------------
    def _solve(self):
        self.solution_set.clear()
        if self.rows == 0 or self.cols == 0 or not self.dictionary:
            return

        visited = [[False] * self.cols for _ in range(self.rows)]
        for r in range(self.rows):
            for c in range(self.cols):
                self._dfs(r, c, self.grid[r][c], visited)

    def _dfs(self, r, c, path_word, visited):
        # Mark
        visited[r][c] = True

        # Prune if no dictionary word starts with current path
        if path_word not in self.prefixes:
            visited[r][c] = False
            return

        # Check full-word match (>= 3 letters)
        if len(path_word) >= 3 and path_word in self.dictionary:
            self.solution_set.add(path_word)

        # Explore neighbors (8 directions)
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue
                nr, nc = r + dr, c + dc
                if 0 <= nr < self.rows and 0 <= nc < self.cols and not visited[nr][nc]:
                    self._dfs(nr, nc, path_word + self.grid[nr][nc], visited)

        # Unmark
        visited[r][c] = False


# ---------------------------
# Example main (per spec)
# ---------------------------
def main():
    grid = [
        ["A", "B", "C", "D"],
        ["E", "F", "G", "H"],
        ["Ie", "J", "K", "L"],
        ["A", "B", "C", "D"]
    ]

    dictionary = ["ABEF", "AFJIEB", "DGKD", "DGKA"]

    mygame = Boggle(grid, dictionary)
    print(mygame.solution())



if __name__ == "__main__":
    main()
