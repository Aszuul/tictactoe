import os
import numpy as np
from random  import randint

class Grid():
    """
    Object representing the tic tac toe grid.

    :attribute coords: dict of the coordinate positions and the current value.
    """
    def __init__(self):
        self.coords = np.full(shape=(3, 3), fill_value=' ', dtype='U1')

    def __str__(self):
        clear_screen()
        groups = []
        for i in range(3):
            groups.append(f" {' | '.join(self.coords[i])} \n")
        return '-----------\n'.join(groups)

    def check(self) -> tuple[bool, str]:
        """
        Checks if the victory condition has been met.
        
        :return: Returns bool for victory or draw, and the character of the victor.
        :rtype: tuple[bool, str]
        """
        for i in range(3):
            if all(self.coords[i, 0] == self.coords[i]) and self.coords[i, 0] in ['X','O']:
                return True, self.coords[i, 0]
            if all(self.coords[0, i] == self.coords[:,i]) and self.coords[0, i] in ['X','O']:
                return True, self.coords[0, i]
        # TODO diagonals
        if len(set([self.coords[0,0], self.coords[1,1], self.coords[2,2]])) == 1 and self.coords[0,0] in ['X','O']:
            return True, self.coords[0,0]
        if len(set([self.coords[0,2], self.coords[1,1], self.coords[2,0]])) == 1 and self.coords[0,2] in ['X','O']:
            return True, self.coords[0,2]
            
        return False, None
    
    def clear(self) -> None:
        self.coords = np.full(shape=(3, 3), fill_value=' ', dtype='U1')

    def comp_move(self) -> tuple[int, int]:
        # get untaken spots
        untaken = np.where(self.coords == ' ')
        # get random index and return coords
        rand_index = randint(0, len(untaken[0]) - 1)
        return untaken[0][rand_index], untaken[1][rand_index]

def clear_screen():
    """Clears the console screen universally."""
    # For Windows
    if os.name == 'nt':
        _ = os.system('cls')
    # For macOS and Linux (posix is the name for non-Windows systems)
    else:
        _ = os.system('clear')