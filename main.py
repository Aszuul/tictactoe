# imports
from grid import Grid

gameboy_art = '''
     _____________
    | _"_________ |
    ||.---------.||  
    |||         |||
    |||         |||
    |||         |||
    ||'---------'/|
    | """"""""""` |
    | ||  ^^^  () |
    |[  ]    ()   |
    | ||          |
    |     _ _     |  Welcome to Tic Tac Toe!
    |          :::|
    |         .::'/
    '""""""""""""`
'''

# Make a tic tac toe game. 
def main():
    # print welcome
    print(gameboy_art)
    # instantiate Game
    game_over = False
    new_game = True
    while new_game:
        game_over = False
        grid = Grid()
        grid.clear()
        # establish players
        players = []
        try:
            player_count = int(input("How many players? (default: 1): ") or 1)
        except TypeError as e:
            print("Please enter a 1 or 2")
        for p in range(player_count):
            name = input(f"What is player{p}'s name: ") or str(p)
            players.append(Player(name=name, cpu=False))
        if player_count < 2:
            while len(players) < 2:
                c = 1
                players.append(Player(name=f"computer {c}", cpu=True))
                c += 1
        # game loop
        while not game_over:
            print(grid)
            for i in range(len(players)):
                if not players[i].cpu:
                    row = int(input(f"{players[i].name}, first enter a row (1-3): ")) -1
                    col = int(input("Now a column (1-3): ")) -1
                else:
                    row, col = grid.comp_move()
                    print(f"Computer plays {row}, {col}")
                
                if i == 0:
                    grid.coords[row, col] = 'X'
                else:
                    grid.coords[row, col] = 'O'
                
                # check for a victory
                over, victor = grid.check()
                if over:
                    print(grid)
                    print(f"{victor} is the winner!")
                    game_over = True
                    break
                elif over and victor == None:
                    print("It's a draw!")
                    game_over = True
                    break
                
        go_again = input("Play another game? Type 'n' to stop: ") or 'y'
        if go_again == 'n':
            new_game = False

class Player():
    """
    Player class

    :attribute name: the name of the player.
    :attribute cpu: whether or not the player is a computer.
    """

    def __init__(self, name: str, cpu: bool):
        self.name = name
        self.cpu = cpu

if __name__ == '__main__':
    main()