from ursina import *

app = Ursina()

base_cube = Entity(model='cube', color=color.yellow)

for i in range(8):
    Entity(
        parent=base_cube,
        model='cube',
        color=color.orange,
        position=(1 + i * 10, 0, 0),
        scale=2
    )

def update():
    base_cube.rotation_y += 1

EditorCamera()

app.run()
