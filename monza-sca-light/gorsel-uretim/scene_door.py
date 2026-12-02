import sys, json, math
sys.path.insert(0, '.')
from lib3d import *
LAB = './labels/'
a = sys.argv[sys.argv.index('--')+1:]
OUT, W, H, S = a[0], int(a[1]), int(a[2]), int(a[3])
sc = reset()
world(sc, (0.5, 0.52, 0.56), 0.12)

ral = mat('ral', (0.5, 0.51, 0.5), 0.5, bump=(1200, 0.04))
wall = mat('wall', (0.045, 0.05, 0.055), 0.9, bump=(300, 0.1))
blk = mat('blk', (0.012, 0.012, 0.014), 0.35)
rock = mat('rock', (0.02, 0.02, 0.022), 0.28, coat=0.4)
silver = mat('silver', (0.8, 0.8, 0.82), 0.25, 1.0)
dgr = mat('dgr', (0.07, 0.07, 0.075), 0.45)


def plane_img(path, w, h, loc, name):
    bpy.ops.mesh.primitive_plane_add(size=1, location=(loc[0]*mm, loc[1]*mm, loc[2]*mm), rotation=(math.pi/2, 0, 0))
    ob = bpy.context.active_object
    ob.scale = (w*mm, h*mm, 1)
    ob.name = name
    m = img_mat(name, path, 0.35)
    ob.data.materials.append(m)
    return ob


box('wall', (5000, 10, 3000), (0, 400, 0), wall, 0)
# door with rim
box('door', (730, 6, 570), (0, 3, 0), ral, 2.0)
# gasket line + hinge hints
for z in (-190, 190):
    box('hinge', (10, 12, 60), (-368, 6, z), dgr, 1.5)
# handle / lock (quarter-turn)
cyl('lock', 17, 8, (320, -4, -120), silver, 'Y', 1.0)
box('lock_lever', (60, 8, 16), (320, -12, -120), silver, 3)
cyl('lock_c', 7, 2, (320, -17, -120), dgr, 'Y', 0.5)

# title + legend plates
plane_img(LAB+'top.png', 560, 52, (0, -3.2, 232), 'top')
box('top_b', (566, 2, 58), (0, -1.5, 232), blk, 0.8)
plane_img(LAB+'legend.png', 560, 52, (0, -3.2, -232), 'legend')
box('leg_b', (566, 2, 58), (0, -1.5, -232), blk, 0.8)

# 20 selector positions
states = {i: 'OTO' for i in range(1, 21)}
for i in (3, 9, 14):
    states[i] = 'EL'
for i in (5, 17):
    states[i] = '0'
cols = [-220, -110, 0, 110, 220]
rows = [130, 40, -50, -140]
pos = {}
n = 1
for r, zr in enumerate(rows):
    for c, xc in enumerate(cols):
        # bezel
        box(f'bez{n}', (31, 5, 23), (xc, -2.5, zr+14), blk, 1.2)
        ang = {'EL': -13, '0': 0, 'OTO': 13}[states[n]]
        box(f'rk{n}', (19, 9, 15), (xc, -9, zr+14), rock, 2.2, rot=(ang, 0, 0))
        box(f'rkd{n}', (14, 0.6, 1.2), (xc, -13.6, zr+14), dgr, 0.1, rot=(ang, 0, 0))
        plane_img(LAB+f'g{n}.png', 82, 26, (xc, -3.1, zr-12), f'lab{n}')
        box(f'labb{n}', (86, 2, 30), (xc, -1.5, zr-12), blk, 0.8)
        pos[n] = (xc, -9, zr+14)
        n += 1

area_light('key', (-500, -1100, 700), (0, 0, 0), 900, 70)
area_light('fill', (700, -1000, 100), (0, 0, 0), 900, 24, (1, 0.96, 0.9))
area_light('rim', (0, -500, 700), (0, 0, 100), 600, 14)
cam = camera((330, -1500, 190), (0, 0, -5), 52)
setup_render(sc, W, H, S, OUT)
sc.view_settings.exposure = -0.7
json.dump(project(sc, cam, {str(k): v for k, v in pos.items()}), open(OUT.replace('.png', '.json'), 'w'))
bpy.ops.render.render(write_still=True)
print('done')
