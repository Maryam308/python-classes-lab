class Game:
    def __init__(self):
        self.turn = 'X'
        self.tie = False
        self.winner = None
        self.board = {
            'a1': None, 'b1': None, 'c1': None,
            'a2': None, 'b2': None, 'c2': None,
            'a3': None, 'b3': None, 'c3': None,
        }
    
    def print_board(self):
        b = self.board
        print(f"""
        A   B   C
    1)  {b['a1'] or ' '} | {b['b1'] or ' '} | {b['c1'] or ' '}
        ----------
    2)  {b['a2'] or ' '} | {b['b2'] or ' '} | {b['c2'] or ' '}
        ----------
    3)  {b['a3'] or ' '} | {b['b3'] or ' '} | {b['c3'] or ' '}
        """)
    
    def print_message(self):
        if self.tie:
            print("Tie game!")
        elif self.winner:
            print(f"{self.winner} wins the game!")
        else:
            print(f"It's player {self.turn}'s turn!")
    
    def render(self):
        self.print_board()
        self.print_message()
    
    def get_move(self):
        while True:
            move = input(f"Enter a valid move (example: A1): ").lower()
            
            # Check if move is a valid board position
            if move not in self.board:
                print("Invalid move! Please enter a position like A1, B2, C3, etc.")
                continue
            
            # Check if position is already taken
            if self.board[move] is not None:
                print("That position is already taken! Please choose an empty space.")
                continue
            
            return move
    
    def check_for_winner(self):
        b = self.board
        
        # Check rows
        if b['a1'] and (b['a1'] == b['b1'] == b['c1']):
            self.winner = b['a1']
        elif b['a2'] and (b['a2'] == b['b2'] == b['c2']):
            self.winner = b['a2']
        elif b['a3'] and (b['a3'] == b['b3'] == b['c3']):
            self.winner = b['a3']
        
        # Check columns
        elif b['a1'] and (b['a1'] == b['a2'] == b['a3']):
            self.winner = b['a1']
        elif b['b1'] and (b['b1'] == b['b2'] == b['b3']):
            self.winner = b['b1']
        elif b['c1'] and (b['c1'] == b['c2'] == b['c3']):
            self.winner = b['c1']
        
        # Check diagonals
        elif b['a1'] and (b['a1'] == b['b2'] == b['c3']):
            self.winner = b['a1']
        elif b['c1'] and (b['c1'] == b['b2'] == b['a3']):
            self.winner = b['c1']
    
    def check_for_tie(self):
        # Check if all positions are filled and there's no winner
        if all(value is not None for value in self.board.values()) and not self.winner:
            self.tie = True
    
    def switch_turn(self):
        self.turn = 'O' if self.turn == 'X' else 'X'
    
    def play_game(self):
        print("Welcome to Tic-Tac-Toe!")
        print("Shall we play a game?")
        
        while not self.winner and not self.tie:
            self.render()
            move = self.get_move()
            
            # Update board with current player's move
            self.board[move] = self.turn
            
            # Check game status
            self.check_for_winner()
            self.check_for_tie()
            
            # Switch turns if game continues
            if not self.winner and not self.tie:
                self.switch_turn()
        
        # Final render to show end state
        self.render()

game_instance = Game()
game_instance.play_game()