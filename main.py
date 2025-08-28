
from entities.board import Board
from entities.player import Player
from entities.dice import Dice
from entities.game_client import GameClient

if __name__ == "__main__":

    # Create Board
    board_size = int(input("Enter the board size: "))
    board = Board(size=board_size)

    # Create Players
    player1 = Player(name="Player 1")
    player2 = Player(name="Player 2")
    player3 = Player(name="Player 3")
    player4 = Player(name="Player 4")

    # Create Dice
    dice = Dice()

    # Create game client
    snake_ladder_game = GameClient(
        players=[player1,player2,player3,player4],
        board=board,
        dice=dice,
    )

    # Start the game
    snake_ladder_game.start()
    snake_ladder_game.render_result()




