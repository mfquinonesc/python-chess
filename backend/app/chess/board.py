from .piece import Piece, Bishop, Pawn, King, Knight, Queen, Rook
from .constants import SIZE


class Board:
    def __init__(self):
        self._pieces = []

    def setup(self):
        for c in range(0, SIZE, 1):
            self._pieces.append(Pawn(6, c, False))
            self._pieces.append(Pawn(1, c, True))

        self._pieces.append(Rook(7, 7, False))
        self._pieces.append(Rook(7, 0, False))
        self._pieces.append(Rook(0, 7, True))
        self._pieces.append(Rook(0, 0, True))

        self._pieces.append(Bishop(7, 5, False))
        self._pieces.append(Bishop(7, 2, False))
        self._pieces.append(Bishop(0, 5, True))
        self._pieces.append(Bishop(0, 2, True))

        self._pieces.append(Knight(7, 6, False))
        self._pieces.append(Knight(7, 1, False))
        self._pieces.append(Knight(0, 6, True))
        self._pieces.append(Knight(0, 1, True))

        self._pieces.append(Queen(7, 3, False))
        self._pieces.append(Queen(0, 3, True))
        self._pieces.append(King(7, 4, False))
        self._pieces.append(King(0, 4, True))

    def set_piece(self, piece: Piece, row: int, col: int):
        self.remove_piece(piece.row, piece.col)
        piece.row = row
        piece.col = col
        self._pieces.append(piece)

    def get_piece(self, row: int, col: int):
        piece = None
        for p in self._pieces:
            if p.get_position() == (row, col):
                return piece
            
        return piece

    def get_pieces(self):
        return self._pieces

    def is_same_piece(self, piece: Piece):
        found_piece = self.get_piece(piece.row, piece.col)
        if not found_piece:
            return False
        if found_piece.color != piece.color:
            return False
        if found_piece.has_been_moved != piece.has_been_moved:
            return False

        return True

    def is_empty_square(self, row: int, col: int):
        if not self.get_piece(row, col):
            return True
        return False

    def is_valid_to_move(self, piece: Piece, row: int, col: int):
        for p in self._pieces:
            if p.get_position() == (row, col) and p.color == piece.color:
                return False

        paths = piece.get_paths()
        attack_path = None
        for path in paths:
            if (row, col) in path:
                attack_path = path

        if not attack_path:
            return False

        print(attack_path)

        return True

    def remove_all(self):
        self._pieces = []

    def remove_piece(self, row: int, col: int):
        piece = self.get_piece(row, col)
        if not piece:
            return

        copy = self._pieces
        self._pieces = []
        for p in copy:
            if p.row != row and p.col != col:
                self._pieces.append(p)

    @staticmethod
    def get_notation(positions: tuple):
        cols = ["a", "b", "c", "d", "e", "f", "g", "h"]
        moves = []
        for p in positions:
            moves.append(f"{cols[p[1]]}{p[0]+1}")
        return moves    

    def __str__(self):
        text = ""
        for p in self._pieces:
            text += f" {p}\n"
        return text
