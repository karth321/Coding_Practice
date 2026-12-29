def square(number):
    '''
    Function to calculate number of grains in a given square.
    '''
    if 1 <= number <= 64:
        return 2**(number - 1)
    else:
        raise ValueError("square must be between 1 and 64")


def total():
    '''
    Function to calculate total number of grains on the board.
    '''
    grain_sum = 0
    for i in range(0, 64, 1):
        grain_sum += 2**i
    return grain_sum
