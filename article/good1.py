%%manim -v WARNING -r 1280,720 CircularVG1
# %%manim -v WARNING -r 720,540 CircularVG1

import numpy as np

THETA = -2
# THETA = -3.14

config.background_color = "#ece6e2"
Text.set_default(
    color=BLUE_E,
)
VMobject.set_default(
    color=BLUE_E,
)
NumberLine.set_default(
    color=BLUE_E,
    include_tip=True,
    include_numbers=False,
    include_ticks=True,
    tip_width=0.25,
)
Dot.set_default(
    color=RED,
)

class CircularVG1(Scene):

    def construct(self):
        ts = [3.0, 4.0, 2.0, 2.5, 3.0, 2.0, 0.0]

        xs = np.arange(1, len(ts) + 1)

        xi, yi = xs[0], ts[0]
        xp, yp = xs[1], ts[1]
        xj, yj = xs[3], ts[3]

        tracker = ValueTracker(ts[1])
        
        chart = BarChart(
            values=ts,
            bar_width=0.2,
            bar_colors=[TEAL_E],
            bar_fill_opacity=0.7,
            tips=True,
        )#.scale(0.8)

        chart.bars.move_to((0.5, 0, 0))

        # remove y-axis numbers (are explicitly added by BarChart)
        chart.y_axis.remove(chart.y_axis.numbers)

        # remove last bar (was used only for padding)
        chart.bars.remove(chart.bars[-1])

        bar = chart.bars[1]
        bar.add_updater(
            lambda m: m.stretch_about_point(tracker.get_value() / m.height, 1, m.get_bottom())
        )

        line = Line(
            chart.c2p(xi, yi),
            chart.c2p(xj, yj),
        )

        line_p_i = Line(
            chart.c2p(xp, yp),
            chart.c2p(xi, yi),
            stroke_color=BLACK,
            stroke_width=2,
        ).add_updater(
            lambda m: m.put_start_and_end_on(
                chart.c2p(xp, tracker.get_value()),
                m.end,
            )
        )

        line_p_j = Line(
            chart.c2p(xp, yp),
            chart.c2p(xj, yj),
            stroke_color=BLACK,
            stroke_width=2,
        ).add_updater(
            lambda m: m.put_start_and_end_on(
                chart.c2p(xp, tracker.get_value()),
                m.end,
            )
        )

        angle_value = 0
        def get_angle():
            angle = Angle(
                line_p_i,
                line_p_j,
                radius=0.4,
                other_angle=False,
                # stroke_color=BLACK,
                stroke_width=2,
            )

            nonlocal angle_value
            angle_value = angle.get_value()
            angle.set_color(RED_E if angle_value > -THETA else BLACK)

            return angle
        
        angle_i_p_j = always_redraw(get_angle)

        angle_label = MathTex(
            r"\theta",
            font_size=32,
            color=BLACK,
        ).move_to(
            chart.c2p(xp, tracker.get_value() - 0.2)
        ).add_updater(
            lambda m: m.move_to(
                chart.c2p(xp, tracker.get_value() - 0.2)
            ).set_color(RED_E if angle_value > -THETA else BLACK)
        )
        
        arc = ArcBetweenPoints(
            line.start,
            line.end,
            angle=THETA,
        )

        arc_polygon = ArcPolygonFromArcs(
            arc,
            stroke_width=0,
            fill_color=BLUE_E,
            fill_opacity=0.2,
        )

        shaded_region = Polygon(
            *(chart.c2p(*c) for c in (
                (xi, 0),
                (xj, 0),
                (xj, yj),
                (xi, yi),
            )),
            stroke_width=0,
            fill_color=BLUE_E,
            fill_opacity=0.2,
            # z_index=-2,
        )


        # angle_theta.add_updater(
        #     lambda m: m.become(Angle(
        #         line_p_i,
        #         line_p_j,
        #         radius=0.2,
        #         other_angle=False,
        #         stroke_color=RED if m.get_value() < -THETA else BLACK,
        #         # stroke_color=RED if tracker.get_value() < 3 else BLACK,
        #         stroke_width=2,
        #     ))
        # )

        # text = DecimalNumber(angle_theta.get_value(degrees=True), unit="^{\circ}")
        # text = DecimalNumber(0, num_decimal_places=3, include_sign=True, unit=None)
        # text.add_updater(
        #     lambda d: d.set_value(angle_i_p_j.get_value())
        # )

        # self.camera.frame.scale(0.5)  # requires MovingCameraScene?
        self.add(arc)
        self.add(arc_polygon)
        self.add(shaded_region)
        self.add(chart)

        self.add(line_p_i)
        self.add(line_p_j)
        self.add(angle_i_p_j)
        self.add(angle_label)

        self.play(tracker.animate.set_value(5)),
        self.wait(0.5)
        self.play(tracker.animate.set_value(4)),
        self.wait(0.5)
        self.play(tracker.animate.set_value(3)),
        self.wait(0.5)
        self.play(tracker.animate.set_value(2.5)),
        self.wait(0.5)
        self.play(tracker.animate.set_value(2)),
        self.wait(0.5)
        self.play(tracker.animate.set_value(3)),
        self.wait(0.5)
        self.play(tracker.animate.set_value(4)),
        self.wait(0.5)
