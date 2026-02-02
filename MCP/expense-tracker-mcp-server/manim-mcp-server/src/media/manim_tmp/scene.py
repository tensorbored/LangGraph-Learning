from manim import *

class RotatingTriangle(Scene):
    def construct(self):
        # Create a triangle
        triangle = Triangle()
        triangle.set_fill(PINK, opacity=0.5)

        # Add the triangle to the scene
        self.play(Create(triangle))

        # Rotate the triangle 360 degrees in 4 seconds
        self.play(
            ApplyMethod(
                triangle.rotate,
                2*PI,
                about_point=triangle.get_center()
            ),
            run_time=4,
            rate_func=linear
        )
        self.wait()
