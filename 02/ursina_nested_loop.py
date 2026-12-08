from ursina import *

app = Ursina()
window.color = color.black

base = Entity()

for y in range(5):
    for x in range(5 - y):
        for z in range(3):
            Entity(
                parent=base,
                model='cube',
                color=color.azure,
                position=(x, y, z),
                scale=0.9
            )

def update():
    base.rotation_y += 1

EditorCamera()

app.run()
