from turtle import position

from ursina import *
import random

app = Ursina()

# Ground
ground = Entity(model='plane', scale=(20, 1, 20), color=color.green, collider='box', position=(0, -2, 0))

falling_objects = []


def spawn_cube_or_human():
    x = random.uniform(-5, 5)
    z = random.uniform(-5, 5)
    if random.choice([True, False]):
        # Cube
        obj = Entity(
            model='cube',
            color=color.random_color(),
            scale=random.uniform(0.5, 2),
            position=(x, random.uniform(5, 15), z),
            collider='box'
        )
        obj.obj_type = 'cube'
    else:
        # Human-like figure
        obj = create_human(position=(x, random.uniform(5, 15), z))
    falling_objects.append(obj)


def create_human(position):
    obj = Entity(position=position, collider='box')
    obj.obj_type = 'human'

    # Torso
    Entity(parent=obj, model='cube', scale=(0.5, 1, 0.3), color=color.azure, position=(0, 0.9, 0))
    # Head
    Entity(parent=obj, model='sphere', scale=0.35, color=color.azure, position=(0, 1.6, 0))
    # Arms
    Entity(parent=obj, model='cube', scale=(0.15, 0.8, 0.15), color=color.azure, position=(-0.4, 1.0, 0))
    Entity(parent=obj, model='cube', scale=(0.15, 0.8, 0.15), color=color.azure, position=(0.4, 1.0, 0))
    # Legs
    Entity(parent=obj, model='cube', scale=(0.2, 0.9, 0.2), color=color.azure, position=(-0.15, 0.0, 0))
    Entity(parent=obj, model='cube', scale=(0.2, 0.9, 0.2), color=color.azure, position=(0.15, 0.0, 0))

    return obj


# Spawn objects
for _ in range(30):
    spawn_cube_or_human()


def update():
    for obj in falling_objects:
        obj.y -= 0.05  # gravity
        if obj.intersects(ground).hit:
            if obj.obj_type == 'cube':
                obj.color = color.red


def input(key):
    if key == 'h':
        hovered = mouse.hovered_entity
        if hovered and hasattr(hovered, 'obj_type'):
            pos = hovered.position
            # Replace cube with human or human with cube
            destroy(hovered)
            if hovered.obj_type == 'cube':
                hovered = create_human(position)
            else:
                hovered = Entity(
                    model='cube',
                    color=color.random_color(),
                    scale=random.uniform(0.5, 2),
                    position=pos,
                    collider='box'
                )
                hovered.obj_type = 'cube'
            falling_objects.append(hovered)


EditorCamera()
app.run()






