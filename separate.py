import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider
from matplotlib.patches import Ellipse
import matplotlib
from math import sqrt, cos, sin, radians
matplotlib.use("QtAgg") 

center1 = np.array((3, 3))
center2 = np.array((8, 3))

# --- Create figure ---
fig, ax = plt.subplots()
plt.subplots_adjust(left=0.1, bottom=0.35)
ax.set_aspect('equal')
ax.set_xlim(0, 12)
ax.set_ylim(0, 8)
ax.grid(True)

# --- Draw ellipses ---
ellipse1 = Ellipse(center1, 4, 2, angle=0, fill=False, edgecolor='tab:cyan', linewidth=2)
ellipse2 = Ellipse(center2, 4, 2, angle=90, fill=False, edgecolor='tab:orange', linewidth=2)
circle1 = plt.Circle(center1, 0.1, color='black')
circle2 = plt.Circle(center2, 0.1, color='black')
circle3 = plt.Circle([1,1], 0.1, color='black')
circle4 = plt.Circle([1,1], 0.1, color='black')
center_line, = ax.plot([center1[0], center2[0]], [center1[1], center2[1]], ls=':')
sep_line, = ax.plot([center1[0], center2[0]], [center1[1], center2[1]], ls='--', color='grey')
circle5 = plt.Circle([1,1], 0.1, color='black')

ax.add_patch(ellipse1)
ax.add_patch(ellipse2)
ax.add_patch(circle1)
ax.add_patch(circle2)
ax.add_patch(circle3)
ax.add_patch(circle4)
ax.add_patch(circle5)


def separate():
    alpha1 = ellipse1.angle
    w1 = ellipse1.width / 2
    h1 = ellipse1.height / 2
    center1 = np.array((ellipse1.center))

    alpha2 = ellipse2.angle
    w2 = ellipse2.width / 2
    h2 = ellipse2.height / 2
    center2 = np.array((ellipse2.center))

    delta_xy = center2 - center1
    delta_hyp = sqrt(delta_xy[0]**2 + delta_xy[1]**2)

    if delta_hyp != 0:
        cos_delta = delta_xy[0] / delta_hyp # cos of center-connecting line
        sin_delta = delta_xy[1] / delta_hyp # sin of center-connecting line

        cos_alpha1_delta = cos(radians(alpha1))*cos_delta + sin(radians(alpha1))*sin_delta
        sin_alpha1_delta = sin(radians(alpha1))*cos_delta - cos(radians(alpha1))*sin_delta
        cos_alpha2_delta = cos(radians(alpha2))*cos_delta + sin(radians(alpha2))*sin_delta
        sin_alpha2_delta = sin(radians(alpha2))*cos_delta - cos(radians(alpha2))*sin_delta

        dist1 = w1*h1/(sqrt((h1*cos_alpha1_delta)**2 + (w1*sin_alpha1_delta)**2)) # distance from center of the first ellipse to its boundary along center-connecting line
        dist2 = w2*h2/(sqrt((h2*cos_alpha2_delta)**2 + (w2*sin_alpha2_delta)**2)) # same for the second one

        circle3.center = center1 + [dist1 * cos_delta, dist1 * sin_delta]
        circle4.center = center2 - [dist2 * cos_delta, dist2 * sin_delta]

        dist1_to_sep = delta_hyp * dist1 / (dist1 + dist2) # distance from center of the first ellipse to the separating line along center-connecting line
        sep_intersec = center1 + [dist1_to_sep * cos_delta, dist1_to_sep * sin_delta] # coordinates of the intersection between separating and center-connecting line
        circle5.center = sep_intersec
        perp_vec = np.array((-sin_delta, cos_delta))
        k=50
        sep_line.set_xdata([sep_intersec[0] - perp_vec[0]*k, sep_intersec[0] + perp_vec[0]*k])
        sep_line.set_ydata([sep_intersec[1] - perp_vec[1]*k, sep_intersec[1] + perp_vec[1]*k])
    else: 
        dist1 = dist2 = 0
        circle3.center = center1
        circle4.center = center2
    


# --- Slider axes ---
ax_angle1  = plt.axes([0.1, 0.25, 0.35, 0.03])
ax_width1  = plt.axes([0.1, 0.20, 0.35, 0.03])
ax_height1 = plt.axes([0.1, 0.15, 0.35, 0.03])
ax_x1 = plt.axes([0.1, 0.10, 0.35, 0.03])
ax_y1 = plt.axes([0.1, 0.05, 0.35, 0.03])


ax_angle2  = plt.axes([0.55, 0.25, 0.35, 0.03])
ax_width2  = plt.axes([0.55, 0.20, 0.35, 0.03])
ax_height2 = plt.axes([0.55, 0.15, 0.35, 0.03])
ax_x2 = plt.axes([0.55, 0.10, 0.35, 0.03])
ax_y2 = plt.axes([0.55, 0.05, 0.35, 0.03])


# --- Sliders ---
s_angle1  = Slider(ax_angle1,  'Angle 1',  0, 180, valinit=0)
s_width1  = Slider(ax_width1,  'Width 1',  0.1, 10, valinit=4)
s_height1 = Slider(ax_height1, 'Height 1', 0.1, 10, valinit=2)
s_x1 = Slider(ax_x1, 'x 1', 0, 12, valinit=center1[0])
s_y1 = Slider(ax_y1, 'y 1', 0, 8, valinit=center1[1])


s_angle2  = Slider(ax_angle2,  'Angle 2',  0, 180, valinit=90)
s_width2  = Slider(ax_width2,  'Width 2',  0.1, 10, valinit=4)
s_height2 = Slider(ax_height2, 'Height 2', 0.1, 10, valinit=2)
s_x2 = Slider(ax_x2, 'x 2', 0, 12, valinit=center2[0])
s_y2 = Slider(ax_y2, 'y 2', 0, 8, valinit=center2[1])

sliders = [s_angle1, s_width1, s_height1, s_x1, s_y1, 
           s_angle2, s_width2, s_height2, s_x2, s_y2]
for s in sliders:
    s.valtext.set_visible(False)

separate()

# --- Update function ---
def update(val):
    ellipse1.angle  = s_angle1.val
    ellipse1.width  = s_width1.val
    ellipse1.height = s_height1.val
    ellipse1.center = [s_x1.val, s_y1.val]
    circle1.center = [s_x1.val, s_y1.val]

    ellipse2.angle  = s_angle2.val
    ellipse2.width  = s_width2.val
    ellipse2.height = s_height2.val
    ellipse2.center = [s_x2.val, s_y2.val]
    circle2.center = [s_x2.val, s_y2.val]

    center_line.set_xdata([s_x1.val, s_x2.val])
    center_line.set_ydata([s_y1.val, s_y2.val])
    
    separate()

    fig.canvas.draw_idle()

# Connect sliders to update
s_angle1.on_changed(update)
s_width1.on_changed(update)
s_height1.on_changed(update)
s_x1.on_changed(update)
s_y1.on_changed(update)


s_angle2.on_changed(update)
s_width2.on_changed(update)
s_height2.on_changed(update)
s_x2.on_changed(update)
s_y2.on_changed(update)

plt.show()