%%manim -v WARNING -r 1280,720 CircularVG2
# %%manim -v WARNING -r 720,540 CircularVG1

import numpy as np

# ANGLE = 180
# ANGLE = 120
THETA = (ANGLE) / 180 * np.pi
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

class CircularVG2(Scene):

    def construct(self):
        ts = [3.0, 4.0, 2.0, 2.5, 3.0, 2.0, 0.0]

        xs = np.arange(1, len(ts) + 1)

        px, py = xs[0], ts[0]
        cx, cy = xs[1], ts[1]

        # rotate point (xi, yi) around (xp, yp) by THETA/2 radians
        theta2 = (np.pi - THETA/2)
        qx = np.cos(theta2) * (px-cx) - np.sin(theta2) * (py-cy) + cx
        qy = np.sin(theta2) * (px-cx) + np.cos(theta2) * (py-cy) + cy

        
        # get line
        print(cy, qy)
        if cy == qy:  # slope == 0
            end_x = xs[-1]
            end_y = cy
        elif cx == qx:  # slope == inf
            end_x = cx
            end_y = 0
        else:
            slope = (qy - cy) / (qx - cx)
            intercept_y = cy - (slope) * cx

            if slope > 0:
                end_x = xs[-1]
                end_y = slope * end_x + intercept_y
            else:  # slope < 0:
                end_x = -intercept_y / slope
                end_y = 0
            
        
        print(end_x, end_y)
        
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

        # bar = chart.bars[1]
        # bar.add_updater(
        #     lambda m: m.stretch_about_point(tracker.get_value() / m.height, 1, m.get_bottom())
        # )

        # line = Line(
        #     chart.c2p(xi, yi),
        #     chart.c2p(xj, yj),
        # )

        line_cp = Line(
            chart.c2p(cx, cy),
            chart.c2p(px, py),
            stroke_color=BLACK,
            stroke_width=2,
        )
        # line_cq = Line(
        #     chart.c2p(cx, cy),
        #     chart.c2p(qx, qy),
        #     stroke_color=BLACK,
        #     stroke_width=2,
        # ).add_updater(
        #     lambda m: m.put_start_and_end_on(
        #         chart.c2p(cx, tracker.get_value()),
        #         m.end,
        #     )
        # )

        line2 = Line(
            chart.c2p(cx, cy),
            chart.c2p(end_x, end_y),
            stroke_color=BLACK,
            stroke_width=2,
        )

        tracker_x = ValueTracker(3)
        tracker_y = ValueTracker(4)


        shaded_region = Polygon(
            *(chart.c2p(*c) for c in (
                (cx, 0),
                (end_x, 0),
                (end_x, end_y),
                (cx, cy),
            )),
            stroke_width=0,
            fill_color=BLUE_E,
            fill_opacity=0.2,
            # z_index=-2,
        )


        dot = Dot(
            chart.c2p(tracker_x.get_value(), tracker_y.get_value())
        ).add_updater(
            lambda m: m.become(Dot(
                chart.c2p(tracker_x.get_value(), tracker_y.get_value())
            ))
        )

        arc = ArcBetweenPoints(
            chart.c2p(px, py),
            dot.get_center(),
            angle=-THETA,
        ).add_updater(
            lambda m: m.become(ArcBetweenPoints(
                chart.c2p(px, py),
                dot.get_center(),
                angle=-THETA,
            ))
        )

        self.add(shaded_region)
        self.add(chart)

        self.add(line_cp)
        # self.add(line_cq)
        self.add(line2)
        self.add(arc)
        self.add(dot)

        self.play(
            # tracker_x.animate.set_value(2),
            tracker_y.animate.set_value(3)
        )

        self.play(
            # tracker_x.animate.set_value(2),
            tracker_y.animate.set_value(2)
        )
        self.play(tracker_x.animate.set_value(4))
        self.play(tracker_x.animate.set_value(4.5))
        self.play(tracker_x.animate.set_value(3))
        self.play(tracker_y.animate.set_value(4))