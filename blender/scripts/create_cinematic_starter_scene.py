"""Create an editable cinematic starter scene. Run inside Blender.
Does not delete existing scene objects. Save the resulting .blend explicitly.
"""
import bpy
import math
from mathutils import Vector

COLLECTION = "AI_Cinematic_Starter"

def get_collection():
    col = bpy.data.collections.get(COLLECTION)
    if col is None:
        col = bpy.data.collections.new(COLLECTION)
        bpy.context.scene.collection.children.link(col)
    return col

def move_to(obj, col):
    for old in list(obj.users_collection):
        old.objects.unlink(obj)
    col.objects.link(obj)

def material(name, color, metallic=0.0, roughness=0.45):
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (*color, 1)
        bsdf.inputs["Metallic"].default_value = metallic
        bsdf.inputs["Roughness"].default_value = roughness
    return mat

def aim(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()

def area_light(col, name, loc, energy, color, size, target):
    data = bpy.data.lights.new(name, "AREA")
    data.energy, data.color, data.shape, data.size = energy, color, "DISK", size
    obj = bpy.data.objects.new(name, data)
    col.objects.link(obj)
    obj.location = loc
    aim(obj, target)

def main():
    scene = bpy.context.scene
    col = get_collection()

    bpy.ops.mesh.primitive_plane_add(size=20, location=(0, 0, 0))
    ground = bpy.context.object
    ground.name = "ENV_Ground"
    move_to(ground, col)
    ground.data.materials.append(material("MAT_Ground_Charcoal", (0.025, 0.032, 0.045), 0.1, 0.7))

    bpy.ops.mesh.primitive_cube_add(size=2, location=(0, 0, 1.15))
    hero = bpy.context.object
    hero.name = "HERO_Block"
    move_to(hero, col)
    hero.data.materials.append(material("MAT_Hero_BrushedSteel", (0.22, 0.31, 0.4), 0.72, 0.24))
    bevel = hero.modifiers.new("MOD_Bevel", "BEVEL")
    bevel.width, bevel.segments = 0.12, 4
    hero.modifiers.new("MOD_WeightedNormals", "WEIGHTED_NORMAL")

    cam_data = bpy.data.cameras.new("CAM_Main")
    cam = bpy.data.objects.new("CAM_Main", cam_data)
    col.objects.link(cam)
    cam.location = (6.4, -9.5, 5.0)
    aim(cam, (0, 0, 1))
    cam_data.lens = 55
    scene.camera = cam

    area_light(col, "LGT_Key", (2.5, -4, 6), 1150, (0.78, 0.86, 1.0), 5, (0, 0, 1))
    area_light(col, "LGT_Rim", (-4, 1.5, 3.5), 1450, (0.28, 0.52, 1.0), 3, (0, 0, 1))
    area_light(col, "LGT_Fill", (4, 3, 2.5), 500, (1.0, 0.55, 0.28), 4, (0, 0, 1))

    world = scene.world or bpy.data.worlds.new("WORLD_Cinematic")
    scene.world = world
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.055, 0.07, 0.095, 1)
    world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.25

    scene.render.engine = "CYCLES"
    scene.cycles.samples = 32
    scene.cycles.use_denoising = True
    scene.render.resolution_x, scene.render.resolution_y = 1920, 1080
    scene.render.resolution_percentage = 50
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = "//renders/preview_"
    scene.view_settings.view_transform = "AgX"
    scene.frame_start, scene.frame_end, scene.render.fps = 1, 120, 24

    hero.rotation_euler[2] = math.radians(-12)
    hero.keyframe_insert(data_path="rotation_euler", frame=1)
    hero.rotation_euler[2] = math.radians(12)
    hero.keyframe_insert(data_path="rotation_euler", frame=120)

    bpy.ops.object.select_all(action="DESELECT")
    hero.select_set(True)
    bpy.context.view_layer.objects.active = hero
    print("Created editable starter scene:", COLLECTION)

if __name__ == "__main__":
    main()
