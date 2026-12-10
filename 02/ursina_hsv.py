from ursina import *

app = Ursina()
window.color = color.black

base = Entity()

for i in range(12):
    Entity(
        parent=base,
        model='cube',
        color=color.hsv(i * 30, 1, 1),
        position=(i, 0, 0),
        scale=0.9
    )

def update():
    base.rotation_y += 1

EditorCamera()

app.run()
