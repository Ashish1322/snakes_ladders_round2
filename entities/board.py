from entities.player import Player

class Board:
    def __init__(self, size: int):
        self.size = size 

    def get_end_point(self) -> int:
        return self.size * self.size

    def is_winner(self, player: Player) -> bool:
        if player.get_pos() == self.get_end_point():
            return True
        return False

