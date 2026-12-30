'''
Program to calculate number of grains
'''

def square(number):
    '''
    Function to calculate number of grains in a given square.
    '''
    if (number < 1) or (number > 64):
        raise ValueError("square must be between 1 and 64")
    return 2**(number - 1)


def total():
    '''
    Function to calculate total number of grains on the board.
    '''
    grain_sum = 0
    for power in range(0, 64, 1):
        grain_sum += 2**power
    return grain_sum
