
class Player:
    def __init__(self, name : str):
        self.name = name
        self.pos = 0
        self.dice_result_history = []
        self.position_history = []
        self.winner = False

    def get_pos(self) -> int:
        return self.pos

    def get_name(self) -> str:
        return self.name
    
    def get_dice_roll_history(self) -> str:
        return ",".join([ str(i) for i in self.dice_result_history])

    def get_pos_history(self) -> str:
        return ",".join([ str(i) for i in self.position_history])

    def upate_pos(self, steps : int, max_limit: int): 
        if not self.pos + steps > max_limit:
            self.pos += steps
            
        self.dice_result_history.append(steps)
        self.position_history.append(self.pos)

    def declare_winner(self):
        self.winner = True

    def get_win_status(self):
        if self.winner:
            return 1
        return 0