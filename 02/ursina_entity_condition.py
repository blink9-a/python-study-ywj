from ursina import *

app = Ursina()

base = Entity()

for i in range(6):
    if i % 2 == 0:
        cube_color = color.orange
        cube_scale = 0.9
    else:
        cube_color = color.azure
        cube_scale = 0.7

    Entity(
        parent=base,
        model='cube',
        color=cube_color,
        position=(i, 0, 0),
        scale=cube_scale
    )


def update():
    base.rotation_y += 1


EditorCamera()
app.run()
