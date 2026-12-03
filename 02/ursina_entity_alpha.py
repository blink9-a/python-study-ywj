from ursina import *

app = Ursina()

window.color = color.black

base_cube = Entity(model='cube', color=color.yellow)

for i in range(8):
    Entity(
        parent=base_cube,
        model='cube',
        color=color.orange,
        position=(1 + i * 3, 0, 0),
        scale=1 + i * 2,
        alpha=0.1
    )

def update():
    base_cube.rotation_y += 1

EditorCamera()

app.run()
