"""
Name:
Peers: (add any collaborators)
References: (anything you checked to solve this)
"""

# PROVIDED TO STUDENTS: get_size is given in the starter code
# DO NOT MODIFY THIS FUNCTION
#____________________________________________________________
def get_size(prompt):
    """Asks the user for a positive whole number and returns it as an int.
    
    Repeats the question until the input is made only of digits and is greater than 0."""
    
    while True:
        text = input(prompt)
        # only accept text made of digits that are bigger than 0
        if text.isdigit() and int(text) > 0:
            return int(text)
        print("Please enter a positive whole number.")
#____________________________________________________________
        
# Task 1: Complete the function "cell_symbol" below
def cell_symbol(row, col): # 2 inputs (ints), 1 output (a string)
    """ Add Your DocString Here """

    # TODO: return "#", "+", or "." depending on whether row and col are even
    pass

# Task 2: Complete the function "print_grid" below
def print_grid(nrows, ncols): # 2 inputs (ints), no outputs
    """ Add Your DocString Here """

    # TODO: use nested loops to print the grid, one row per line
    pass

# Task 3: Complete the function "main" below
def main():
    """ Add Your DocString Here """

    # TODO: ask for the number of rows and columns, print the grid, then ask "Make another grid? (y/n): " and repeat if the answer is y
    pass

# DO NOT MODIFY ANYTHING BELOW THIS LINE:
#____________________________________________________________
if __name__ == "__main__":
    main()