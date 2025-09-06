from manim import *

class GridReference(Scene):
    def construct(self):
        # Create the main grid
        grid = NumberPlane(
            x_range=[-7, 7, 1],
            y_range=[-4, 4, 1],
            x_length=14,
            y_length=8,
            background_line_style={
                "stroke_color": BLUE_D,
                "stroke_width": 0.7,
                "stroke_opacity": 0.4
            }
        )
        
        # Add numbers to grid points
        numbers = VGroup()
        for x in range(-7, 8):
            for y in range(-4, 5):
                # Create number with coordinates
                num = Text(f"({x},{y})", font_size=16)
                num.move_to(grid.c2p(x, y))
                numbers.add(num)

        # Show the grid and numbers
        self.play(Create(grid))
        self.play(Write(numbers))
        self.wait(2)

        # Save this as a reference - later we can add:
        # self.play(FadeOut(grid), FadeOut(numbers))
        # [Rest of the animation will go here]