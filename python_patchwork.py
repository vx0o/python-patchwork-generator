from graphix import Window, Circle, Rectangle, Polygon, Line, Point
import random
import time


"""This program draws a patchwork quilt pattern based on user-defined size and colours."""


def get_size():
    """Gets size from user input and validates it."""

    size_list = [5, 7, 9]

    while True:
        s = input("Enter size (5, 7, 9)") # Get size input from user
        if not s.isdigit() or int(s) <= 0:
            print("Enter a valid number") # Check if input is a digit
        else:
            size = int(s) # Convert input to integer
            if size in size_list:
                return size
            else:
                print("Invalid size. Please enter 5, 7, or 9")



def get_colours():
    """Gets 3 colours from user input and validates them."""

    permitted_colours = ["red", "green", "blue", "pink", "orange", "purple"]
    colours = []
    
    for i in range(1, 4, 1): # Loop to get 3 colours, used range to count from 1 to 3
        while True:
            c = input(f"Enter colour no. {i}: ").strip() # Get colour input from user and strip whitespace

            if c == "" or c.lower() not in permitted_colours or c.lower() in colours: # Validate colour input
                print("Invalid colour.")
            else:
                colours.append(c.lower())
                break # Add valid colour to list and break loop

    return colours

def get_shuffle_moves():
    """Gets shuffle moves from user input and validates them."""

    while True:
        number = input("Enter number of moves to shuffle: ")
        if not number.isdigit() or int(number) <= 0:
            print("Enter a valid number")
        else:
            return int(number)
        
def get_neighbour_positions(blank_row, blank_col, size):
    """Figures out which tiles are next to the blank tile."""

    neighbours = []
    if blank_row > 0: # Up
        neighbours.append((blank_row - 1, blank_col))
    if blank_row < size - 1: # Down
        neighbours.append((blank_row + 1, blank_col))
    if blank_col > 0: # Left
        neighbours.append((blank_row, blank_col - 1))
    if blank_col < size - 1: # Right
        neighbours.append((blank_row, blank_col + 1))
    return neighbours

def slide_tile(win, tiles, from_row, from_col, blank_row, blank_col):
    """Animates sliding a tile into the blank space and updates the tiles data structure."""
    tile = tiles[from_row][from_col] # Get the tile to be moved
    dx = (blank_col - from_col) * 100 # Calculate distance to move in x and y directions
    dy = (blank_row - from_row) * 100 # Calculate distance to move in x and y directions
    steps = 20 #   Number of animation steps
    step_x = dx // steps
    step_y = dy // steps    

    for _ in range(steps): # Animate the tile movement
        for shape in tile["shapes"]: # Move each shape in the tile
            shape.move(step_x, step_y) # Move shape by step amounts
        time.sleep(0.05)

    tiles[blank_row][blank_col] = tile # Update tiles data structure
    tiles[from_row][from_col] = None # Set the old position to None     

    return from_row, from_col


def shuffle_tiles(win, tiles, blank_row, blank_col, moves, size):
    """pick random neighbour, slide it, update blank position."""
    for _ in range(moves):
        neighbours = get_neighbour_positions(blank_row, blank_col, size) # Get neighbour positions
        from_row, from_col = random.choice(neighbours) # Pick a random neighbour
        blank_row, blank_col = slide_tile(win, tiles, from_row, from_col, blank_row, blank_col) # Slide the tile into the blank space and update blank position
    return blank_row, blank_col

def is_solved(tiles, target_layout):
    """Checks if the current tile layout matches the target layout."""
    size = len(tiles)
    for r in range(size):
        for c in range(size):
            tile = tiles[r][c]
            target = target_layout[r][c]

            if tile is None:
            
                if target is not None:
                    return False
                continue
            
            if (tile["type"], tile["colour"]) != target:
                return False
                
    return True


def draw_circle(win, centre_x, centre_y, radius, colour):
    """Draws a circle on the given window and returns the circle object."""

    centre = Point(centre_x, centre_y) # Create centre point
    c = Circle(centre, radius) # Create circle object
    c.fill_colour = colour
    c.outline_colour = colour
    c.draw(win)
    return c
    
def draw_rectangle(win, tl, br, colour):
    """Draws a rectangle on the given window and returns the rectangle object."""

    rec = Rectangle(tl, br)
    rec.fill_colour = colour
    rec.outline_colour = colour
    rec.draw(win)
    return rec


def draw_line_pair(win, x0, y0, i, colour):
    """Draws the pair of lines pattern on the given window and returns the line objects."""

    lines1 = Line(Point(x0 + i*10, y0), Point(x0 + 100, y0 + (i+1)* 10)) # Create line from top to right
    lines1.outline_colour = colour
    lines1.draw(win)

    lines2 = Line(Point(x0, y0 + i*10), Point(x0 + (i+1)*10, y0 + 100)) # Create line from left to bottom
    lines2.outline_colour = colour
    lines2.draw(win)

    return lines1, lines2
    

def draw_diamond(win, centre_x, centre_y, w, h, colour):
    """Draws a diamond shape on the given window."""

    top = Point(centre_x, centre_y - h) 
    right = Point(centre_x + w, centre_y)
    bottom = Point(centre_x, centre_y + h)
    left = Point(centre_x - w, centre_y)

    diamond = Polygon([top, right, bottom, left]) # Create diamond polygon in a list
    diamond.fill_colour = colour
    diamond.outline_colour = colour
    diamond.draw(win)
    return diamond

def draw_diamond_band(win, x0, y0, band_top_y, patch_colour):
    """Draws a band of diamonds on the given window."""
    shapes = []

    w = 5 # half-width
    h = 10 # half-height

    colour = patch_colour # band colour
    colour_d = "white" # diamond colour

    """Draw band rectangle"""
    top_left = Point(x0 + 0, y0 + band_top_y) #band_top_y is the y-coordinate of the top of the band, used when calling the helper function in the penultimum patch
    bottom_right = Point(x0 + 100, y0 + band_top_y + 20)

    shapes.append(draw_rectangle(win, top_left, bottom_right, colour))

    row_y = band_top_y + 10 # y-coordinate of the centre of the diamonds
    
    """Draw diamonds"""
    for i in range(4):
        cx = x0 + 20 + 20*i # x-coordinate of the centre of the diamond
        cy = y0 + row_y # y-coordinate of the centre of the diamond
        shapes.append(draw_diamond(win, cx, cy, w, h, colour_d))    
    
    shapes.append(draw_diamond(win, x0 + 0, y0 + row_y, w, h, colour_d))   # Leftmost diamond
    shapes.append(draw_diamond(win, x0 + 100, y0 + row_y, w, h, colour_d)) # Rightmost diamond
    return shapes

    

def draw_circle_band(win, x0, y0, band_top_y, patch_colour):
    """Draws a band of circles on the given window."""

    shapes = []
    radius_b = 10 # radius of big circles
    radius_s = 5 # radius of small circles

    colour_b = patch_colour # big circles colour
    colour_s = "white"  # small circle colour
    centre_y = y0 + band_top_y + 10

    """Draw band big circle"""
    for i in range(5):
        cx_b = x0 + 10 + 20*i # x-coordinate of the centre of the big circle
        shapes.append(draw_circle(win, cx_b, centre_y, radius_b, colour_b))
    
    """Draw band small circle"""
    for i in range(4):
        cx_s = x0 + 20 + 20*i
        shapes.append(draw_circle(win, cx_s, centre_y, radius_s, colour_s))
    return shapes


def draw_blank_patch(win, x0, y0, patch_colour):
    """Draws a blank patch on the given window."""

    shapes = []

    top_left = Point(x0, y0)
    bottom_right = Point(x0 + 100, y0 + 100)

    shapes.append(draw_rectangle(win, top_left, bottom_right, patch_colour))
    return shapes
    
def draw_final_patch(win, x0, y0, patch_colour):
    """Draws the final patch on the given window."""
    shapes = []

    for i in range(10): 
        line1, line2 = draw_line_pair(win, x0, y0, i, patch_colour)
        shapes.append(line1)
        shapes.append(line2)
    
    return shapes


    
def draw_penultimum_patch(win, x0, y0, patch_colour):
    """Draws the penultimum patch on the given window."""
    shapes = []
    
    for i in range(5):
        band_top_y = i * 20
        if i % 2 == 0:
            band = draw_diamond_band  # Draw diamond band
        else:
            band = draw_circle_band # Draw circle band
        shapes.extend(band(win, x0, y0, band_top_y,  patch_colour)) # Draw band and add returned shapes to list 
    
    return shapes   



def decide_patch(row, col, size):
    """Decides the type and colour index of the patch based on its position."""

    # decide colour index
    centre = size // 2 # Get centre index
    if (row == centre) or (col == centre):  # Middle row or column
        colour_index = 1
    elif (row < centre and col < centre) or (row > centre and col > centre): # Top-left or bottom-right quadrant
        colour_index = 0
    else: # Top-right or bottom-left quadrant
        colour_index = 2
    
    if col % 2 == 0: # Even column
        patch_type = "final"
    elif col % 2 == 1 and row != 0 and row != size - 1:    # Odd column but not in first or last row
        patch_type = "penultimum"
    else: # First or last row in odd column
        patch_type = "blank"

    return patch_type, colour_index


def draw_patchwork(win, size, colours):
    """Draws the patchwork on the given window."""

    tiles = []

    for row in range(size):
        row_tiles = []
        for col in range(size):
            x0 = col * 100
            y0 = row * 100

            patch_type, colour_index = decide_patch(row, col, size) # Get patch type and colour index
            colour = colours[colour_index] # Get patch colour

            if patch_type == "final": 
                shapes = draw_final_patch(win, x0, y0, colour)
            elif patch_type == "penultimum":
                shapes = draw_penultimum_patch(win, x0, y0, colour)
            else:
                shapes = draw_blank_patch(win, x0, y0, colour)

            tile = {"row": row, "col": col, "shapes": shapes, "type": patch_type, "colour": colour_index}

            row_tiles.append(tile)
        tiles.append(row_tiles)
    return tiles


def build_target_layout(size, tiles):
    """Builds the target layout for checking if the puzzle is solved."""
    target_layout = [] # Create target layout for checking if puzzle is solved
    for r in range(size): # Iterate through rows
        row_layout = [] # Create a list for each row
        for c in range(size): # Iterate through columns
            tile = tiles[r][c] # Get the tile at the current position
            if tile is None:    # If the tile is None, append None to the row layout    
                row_layout.append(None)
            else:
                row_layout.append((tile["type"], tile["colour"])) # Append a tuple of (type, colour) to the row layout  
        target_layout.append(row_layout)
    return target_layout


def main():
    

    size = get_size()
    colours = get_colours()
    
    win_size = size * 100
    win = Window("Patchwork", win_size, win_size)

    tiles = draw_patchwork(win, size, colours)

    win.get_mouse()
    
    blank_row = size - 1
    blank_col = size - 1
    tile_to_remove = tiles[blank_row][blank_col]

    for shape in tile_to_remove["shapes"]: # Remove shapes of the blank tile from the window
        shape.undraw()
    tiles[blank_row][blank_col] = None # Set the blank tile position to None

    target_layout = build_target_layout(size, tiles) # Build the target layout for checking if the puzzle is solved
 
    while True:
        moves = get_shuffle_moves()# Get number of shuffle moves from user
        blank_row, blank_col = shuffle_tiles(win, tiles, blank_row, blank_col, moves, size)
        
        while True:
            click = win.get_mouse()
            col = click.x // 100
            row = click.y // 100
             
            if row < 0 or row >= size or col < 0 or col >= size: # Click outside grid
                continue

            if tiles[row][col] is None: # Clicked on blank tile
                continue
            
            """Check if clicked tile is a neighbour of the blank tile"""
            neighbours = get_neighbour_positions(blank_row, blank_col, size)
            if (row, col) in neighbours:
                blank_row, blank_col = slide_tile(win, tiles, row, col, blank_row, blank_col)
                if is_solved(tiles, target_layout):
                    print("Congratulations! You solved the puzzle.")
                    break
            
        question = input("Do you want to play again? (yes/no): ").strip().lower() # Ask user if they want to play again
        if question != "yes":
            break   

        
    win.get_mouse()
    win.close()



if __name__ == "__main__":  
    main()