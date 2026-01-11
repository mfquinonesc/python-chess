from .constants import SIZE


class Piece:

    def __init__(self, row: int, col: int, color: bool = True):
        self._row = row
        self._col = col
        self._color = color
        self._name = "Piece"
        self._has_been_moved = False
        self._previous_position = (row, col)

    def is_same_piece(self, piece) -> bool:
        if not isinstance(piece, Piece):
            return False

        return (
            self._row == piece.row
            and self._col == piece.col
            and self._color == piece.color
            and self._name == piece.name
            and self._has_been_moved == piece.has_been_moved
        )

    def has_been_moved(self) -> bool:
        return self._has_been_moved

    def get_previous_position(self) -> bool:
        return self._previous_position

    def get_position(self) -> tuple:
        return (self._row, self._col)

    def update_position(self, row: int, col: int) -> bool:
        if (row, col) in self.get_valid_squares():
            self._previous_position = (self._row, self._col)
            self._row = row
            self._col = col
            self._has_been_moved = True
            return True

        return False

    def get_valid_squares(self) -> list:
        paths = self.get_paths()
        squares = []
        for path in paths:
            squares.extend(path)
        return squares

    def get_paths(self) -> list:
        start_row = self._row - 1 if self._row > 0 else 0
        end_row = self._row + 2 if self._row + 2 <= SIZE else SIZE
        start_col = self._col - 1 if self._col > 0 else 0
        end_col = self._col + 2 if self._col + 2 <= SIZE else SIZE

        paths = []
        for r in range(start_row, end_row, 1):
            for c in range(start_col, end_col, 1):
                if (r, c) != self.get_position():
                    paths.append([(r, c)])

        return paths

    def get_notation(self) -> str:
        cols = ["a", "b", "c", "d", "e", "f", "g", "h"]
        return f"{self._name[0].upper()}{cols[self._col]}{self._row+1}"

    def __repr__(self):
        return self.__str__()

    def __str__(self):
        return (
            f"{'White'if self._color else 'Black'} {self._name} {self.get_position()}"
        )


class King(Piece):

    def __init__(self, row, col, color=True):
        super().__init__(row, col, color)
        self._name = "King"


class Bishop(Piece):

    def __init__(self, row, col, color=True):
        super().__init__(row, col, color)
        self._name = "Bishop"

    def get_paths(self):
        b_minus = self._col + self._row
        b_plus = self._col - self._row
        paths = [[], []]
        for r in range(0, SIZE, 1):
            c = b_plus + r
            if c >= 0 and c < SIZE and (r, c) != self.get_position():
                paths[0].append((r, c))

            c = b_minus - r
            if c >= 0 and c < SIZE and (r, c) != self.get_position():
                paths[1].append((r, c))

        return paths


class Rook(Piece):

    def __init__(self, row, col, color=True):
        super().__init__(row, col, color)
        self._name = "Rook"

    def get_paths(self):
        paths = [[], []]
        for x in range(0, SIZE, 1):
            p = (self._row, x)
            if p != self.get_position():
                paths[0].append(p)

            p = (x, self._col)
            if p != self.get_position():
                paths[1].append(p)

        return paths


class Queen(Piece):

    def __init__(self, row, col, color=True):
        super().__init__(row, col, color)
        self._name = "Queen"

    def get_paths(self):
        paths = []
        bishop = Bishop(self._row, self._col, self._color)
        paths.extend(bishop.get_paths())

        rook = Rook(self._row, self._col, self._color)
        paths.extend(rook.get_paths())

        return paths


class Pawn(Piece):

    def __init__(self, row, col, color=True):
        super().__init__(row, col, color)
        self._name = "Pawn"

    def get_paths(self):
        positions = Piece(self._row, self._col, self._color).get_valid_squares()
        paths = []

        for p in positions:
            if self._color and p[0] > self._row:
                paths.append([p])
            if not self._color and p[0] < self._row:
                paths.append([p])

        if not self._has_been_moved:
            for path in paths:
                if self._col == path[0][1]:
                    row = self._row + (2 if self._color else -2)
                    path.append((row, self._col))

        return paths


class Knight(Piece):

    def __init__(self, row, col, color=True):
        super().__init__(row, col, color)
        self._name = "Knight"

    def get_paths(self):
        positions = [
            (1, 2),
            (-1, -2),
            (1, -2),
            (-1, 2),
            (2, 1),
            (-2, -1),
            (2, -1),
            (-2, 1),
        ]
        paths = []
        for p in positions:
            row = p[0] + self._row
            col = p[1] + self._col
            if row >= 0 and row < 8 and col >= 0 and col < 8:
                paths.append([(row, col)])

        return paths
