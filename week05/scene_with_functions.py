from graphics import Canvas
import math
    
CANVAS_WIDTH = 400
CANVAS_HEIGHT = 300

CLOUD_WIDTH = 120
CLOUD_HEIGHT = 80

TRUNK_HEIGHT = 80
TRUNK_WIDTH = 20
LEAVES_SIZE = 60

TREE_BOTTOM_Y = CANVAS_HEIGHT - 20 

def main():
    canvas = Canvas(CANVAS_WIDTH, CANVAS_HEIGHT)
    draw_cloud(canvas, 140, 10, 'salmon')
    draw_cloud(canvas, 280, 50, 'lightblue')
    draw_cloud(canvas, 60, 100, 'pink')
    # TODO: draw three trees
    draw_tree(canvas, 100, TREE_BOTTOM_Y)
    draw_tree(canvas, 200, TREE_BOTTOM_Y)
    draw_tree(canvas, 300, TREE_BOTTOM_Y)
    

def draw_cloud(canvas, x, y, color):
    """
    This function draws one cloud. You can call it and pass in 
    different values of x and y (the location of the cloud) and
    color (the color of the cloud). 
    """
    cloud_bottom_start_y = y + (1/3) * CLOUD_HEIGHT
    cloud_bottom_end_y = y + CLOUD_HEIGHT
    cloud_top_start_x = x + (1/4) * CLOUD_WIDTH
    cloud_top_end_x = x + (3/4) * CLOUD_WIDTH
    # Bottom two puffs
    canvas.create_oval(
        x, 
        cloud_bottom_start_y,
        x + (3/4) * CLOUD_WIDTH,
        cloud_bottom_end_y,
        color
    )
    canvas.create_oval(
        x + (1/4) * CLOUD_WIDTH, 
        cloud_bottom_start_y,
        x + CLOUD_WIDTH,
        cloud_bottom_end_y,
        color
    )

    # Top puff
    canvas.create_oval(
        cloud_top_start_x,
        y,
        cloud_top_end_x,
        y + (2/3) * CLOUD_HEIGHT,
        color
    )

# TODO: You should define a function like draw_cloud
# for trees, as well as for any extra elements in the scene.

draw_tree(canvas, x, y):
    """
    This function draws one tree. You can call it and pass in 
    different values of x and y (the location of the tree). 
    """
    # Draw the trunk
    canvas.create_rectangle(
        x - TRUNK_WIDTH // 2,
        y - TRUNK_HEIGHT,
        x + TRUNK_WIDTH // 2,
        y,
        "brown"
    )
    # Draw the leaves
    canvas.create_oval(
        x - LEAVES_SIZE // 2,
        y - TRUNK_HEIGHT - LEAVES_SIZE // 2,
        x + LEAVES_SIZE // 2,
        y - TRUNK_HEIGHT + LEAVES_SIZE // 2,
        "green"
    )

if __name__ == '__main__':
    main()