"""
Name: Marla Amarsaikhan
Even-Odd Grid: example solution
"""

# PROVIDED TO STUDENTS: get_size is given in the starter code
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
        
def cell_symbol(row, col):
    """Returns the symbol for the cell at (row,col).

    Returns "#" if both the row and the column are even,
    "+" if exactly one of them is even, and "." if neither is."""
    
    # count how many of the two numbers are even
    count = 0
    if row % 2 == 0:
        count = count + 1
    if col % 2 == 0:
        count = count + 1
        
    # choose the symbol based on the count
    if count == 2:
        return "#"
    elif count == 1:
        return "+"
    else:
        return "."
    
def print_grid(nrows, ncols):
    """Prints a grid with nrows rows and ncols columns of symbols.

    The outer loop goes through the rows and the inner loop goes through the columns.
    Each row is printed on its own line."""

    # outer loop: one row at a time
    for row in range(nrows):
        # inner loop: each column in this row
        for col in range(ncols):
            # stay on the same line
            print(cell_symbol(row, col), end=" ")
        # row finished: move to a new line
        print()
            
def main():
    """Asks for a grid size, prints the grid, and repeats if the user wants."""
    while True:
        nrows = get_size("How many rows? ")
        ncols = get_size("How many columns? ")
        print_grid(nrows, ncols)
        again = input("Make another grid? (y/n): ")
        # stop unless the user types y
        if again != "y":
            break
    print("Goodbye!")
        
# DO NOT MODIFY ANYTHING BELOW THIS LINE:
#____________________________________________________________
if __name__ == "__main__":
    main()