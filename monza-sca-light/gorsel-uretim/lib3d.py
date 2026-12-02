import bpy, math, json, sys
from mathutils import Vector
mm = 0.001


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    return sc


def mat(name, col, rough=0.5, metal=0.0, emit=None, es=0.0, coat=0.0, trans=0.0, bump=None):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if emit:
        b.inputs['Emission Color'].default_value = (*emit, 1)
        b.inputs['Emission Strength'].default_value = es
    if coat:
        b.inputs['Coat Weight'].default_value = coat
    if trans:
        b.inputs['Transmission Weight'].default_value = trans
    if bump:
        tex = nt.nodes.new('ShaderNodeTexNoise')
        tex.inputs['Scale'].default_value = bump[0]
        tex.inputs['Detail'].default_value = 8
        bn = nt.nodes.new('ShaderNodeBump')
        bn.inputs['Strength'].default_value = bump[1]
        bn.inputs['Distance'].default_value = 0.0005
        nt.links.new(tex.outputs['Fac'], bn.inputs['Height'])
        nt.links.new(bn.outputs['Normal'], b.inputs['Normal'])
    return m


def img_mat(name, path, rough=0.4, emit=False):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    t = nt.nodes.new('ShaderNodeTexImage')
    t.image = bpy.data.images.load(path)
    nt.links.new(t.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough
    return m


def _fin(ob, m, bevel):
    if m is not None:
        ob.data.materials.append(m)
    if bevel:
        md = ob.modifiers.new('bev', 'BEVEL')
        md.width = bevel * mm
        md.segments = 3
        md.limit_method = 'ANGLE'
    bpy.ops.object.shade_smooth()
    return ob


def box(name, size, loc, m, bevel=0.6, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(loc[0]*mm, loc[1]*mm, loc[2]*mm))
    ob = bpy.context.active_object
    ob.name = name
    ob.scale = (size[0]*mm, size[1]*mm, size[2]*mm)
    ob.rotation_euler = tuple(math.radians(r) for r in rot)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return _fin(ob, m, bevel)


def cyl(name, r, depth, loc, m, axis='Y', bevel=0.3, verts=40):
    rot = {'X': (0, math.pi/2, 0), 'Y': (math.pi/2, 0, 0), 'Z': (0, 0, 0)}[axis]
    bpy.ops.mesh.primitive_cylinder_add(radius=r*mm, depth=depth*mm, vertices=verts,
                                        location=(loc[0]*mm, loc[1]*mm, loc[2]*mm), rotation=rot)
    ob = bpy.context.active_object
    ob.name = name
    return _fin(ob, m, bevel)


def wire(name, pts, r, m):
    cu = bpy.data.curves.new(name, 'CURVE')
    cu.dimensions = '3D'
    cu.bevel_depth = r*mm
    cu.bevel_resolution = 4
    cu.use_fill_caps = True
    sp = cu.splines.new('BEZIER')
    sp.bezier_points.add(len(pts)-1)
    for p, (x, y, z) in zip(sp.bezier_points, pts):
        p.co = (x*mm, y*mm, z*mm)
        p.handle_left_type = p.handle_right_type = 'AUTO'
    ob = bpy.data.objects.new(name, cu)
    ob.data.materials.append(m)
    bpy.context.collection.objects.link(ob)
    return ob


def area_light(name, loc, target, size, power, color=(1, 1, 1)):
    ld = bpy.data.lights.new(name, 'AREA')
    ld.energy = power
    ld.size = size*mm
    ld.color = color
    ob = bpy.data.objects.new(name, ld)
    bpy.context.collection.objects.link(ob)
    ob.location = (loc[0]*mm, loc[1]*mm, loc[2]*mm)
    d = Vector((target[0]-loc[0], target[1]-loc[1], target[2]-loc[2]))
    ob.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    return ob


def camera(loc, target, lens=35):
    cd = bpy.data.cameras.new('cam')
    cd.lens = lens
    ob = bpy.data.objects.new('cam', cd)
    bpy.context.collection.objects.link(ob)
    ob.location = (loc[0]*mm, loc[1]*mm, loc[2]*mm)
    d = Vector((target[0]-loc[0], target[1]-loc[1], target[2]-loc[2]))
    ob.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    bpy.context.scene.camera = ob
    return ob


def setup_render(sc, w, h, samples, out):
    sc.render.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.samples = samples
    sc.cycles.use_denoising = True
    try:
        sc.cycles.denoiser = 'OPENIMAGEDENOISE'
    except Exception:
        pass
    sc.cycles.max_bounces = 6
    sc.render.resolution_x = w
    sc.render.resolution_y = h
    sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = 'PNG'
    sc.render.filepath = out
    try:
        sc.view_settings.view_transform = 'AgX'
    except Exception:
        pass
    sc.render.threads_mode = 'AUTO'


def world(sc, col=(0.5, 0.52, 0.55), strength=0.6):
    w = bpy.data.worlds.new('w')
    sc.world = w
    w.use_nodes = True
    bg = w.node_tree.nodes['Background']
    bg.inputs['Color'].default_value = (*col, 1)
    bg.inputs['Strength'].default_value = strength


def project(sc, cam, pts):
    from bpy_extras.object_utils import world_to_camera_view
    res = {}
    for k, (x, y, z) in pts.items():
        v = world_to_camera_view(sc, cam, Vector((x*mm, y*mm, z*mm)))
        res[k] = (v.x*sc.render.resolution_x, (1-v.y)*sc.render.resolution_y)
    return res
