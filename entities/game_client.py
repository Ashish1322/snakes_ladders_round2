
from typing import List
import pandas as pd

from entities.board import Board
from entities.player import Player
from entities.dice import Dice


class GameClient:

    def __init__(self, players: List[Player], dice: Dice, board: Board):
        self.players = players
        self.dice = dice
        self.board = board
        self.winner = None

    def move_player(self, player: Player):
        dice_result = self.dice.roll()
        player.upate_pos(steps = dice_result, max_limit=self.board.get_end_point())

    def render_result(self):

        players_col = []
        dice_roll_history = []
        position_history = []
        win_status = []

        for player in self.players:
            players_col.append(player.get_name())
            dice_roll_history.append(player.get_dice_roll_history())
            position_history.append(player.get_pos_history())
            win_status.append(player.get_win_status())

        data = {
            "Players" : players_col,
            "Dice Roll History" : dice_roll_history,
            "Position History" : position_history,
            "Win Status" : win_status
        }
        df = pd.DataFrame(data=data)
        print(df)

    def start(self):
        while self.winner is None:
            for player in self.players:
                self.move_player(player)
                if self.board.is_winner(player):
                    self.winner = player
                    player.declare_winner()
                    break
        

                

