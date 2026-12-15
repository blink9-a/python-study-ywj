from ursina import *

app = Ursina()
window.color = color.black

base = Entity(model='cube', color=color.white)

for k in range(3):
    for j in range(3):
        for i in range(12):
            Entity(
                parent=base,
                model='cube',
                color=color.hsv(i * 30, 1, 1),
                scale=i + 2,
                rotation_y=i * 30,
                alpha=0.1,
                position=(30 * j, 30 * k, 0)
            )

def update():
    base.rotation_y += 1

EditorCamera()

app.run()
