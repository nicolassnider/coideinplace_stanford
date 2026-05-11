"""
Assignment: Draw the Indonesian Flag.

Students in Code in Place are from 150 different countries! 
Wow. Let's celebrate our international class by drawing flags. 

The Indonesian flag consists of two horizontal stripes:
- Red on top (covers the top half of the canvas)
- White on bottom (the canvas is white by default)

Canvas dimensions are defined as constants below.
The flag is drawn using a red rectangle covering the top half.
"""

from graphics import Canvas

# Canvas dimensions
CANVAS_WIDTH = 450
CANVAS_HEIGHT = 300

# Flag stripe configuration
FLAG_STRIPE_HEIGHT_RATIO = 0.5  # Top stripe is 50% of canvas
FLAG_COLOR_TOP = 'red'


def draw_indonesian_flag(canvas):
    """
    Draw the Indonesian flag on the given canvas.
    
    The Indonesian flag has two horizontal stripes:
    - Top half: Red
    - Bottom half: White (default canvas background)
    
    Args:
        canvas: A Canvas object where the flag will be drawn.
    """
    stripe_height = CANVAS_HEIGHT * FLAG_STRIPE_HEIGHT_RATIO
    
    canvas.create_rectangle(
        x1=0,
        y1=0,
        x2=CANVAS_WIDTH,
        y2=stripe_height,
        color=FLAG_COLOR_TOP
    )


def main():
    """Initialize the canvas and draw the flag."""
    canvas = Canvas(CANVAS_WIDTH, CANVAS_HEIGHT)
    draw_indonesian_flag(canvas)


if __name__ == '__main__':
    main()


