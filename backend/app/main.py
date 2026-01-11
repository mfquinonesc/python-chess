from app.chess import Board, Piece, King, Bishop, Rook, Queen, Pawn, Knight

pieces = [
    Pawn,
    Rook,
    Knight,
    Bishop,
    Queen,
    King
]

row, col = 5, 5
color = False  # False = negras, True = blancas (según tu diseño)

for piece_cls in pieces:
    piece = piece_cls(row, col, color)
    print(f"\n=== {piece_cls.__name__} ===")
    print("paths:", piece.get_paths())
    print("squares:", piece.get_valid_squares())


board = Board()
board.setup()

for p in board.get_pieces():
    print(p)

print(board.get_pieces())