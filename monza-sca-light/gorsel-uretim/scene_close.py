import sys, json, math
sys.path.insert(0, '.')
from lib3d import *
from mathutils import Matrix, Vector

a = sys.argv[sys.argv.index('--')+1:]
OUT, W, H, S = a[0], int(a[1]), int(a[2]), int(a[3])

sc = reset()
world(sc, (0.55, 0.57, 0.6), 0.12)

# ---------- materials
ral = mat('ral7035', (0.52, 0.53, 0.52), 0.55, bump=(900, 0.05))
plate = mat('plate', (0.75, 0.27, 0.03), 0.45, 0.3)
wall = mat('wall', (0.045, 0.05, 0.055), 0.9, bump=(300, 0.1))
alu = mat('alu', (0.78, 0.78, 0.8), 0.28, 1.0)
alu_d = mat('alu_dark', (0.35, 0.36, 0.38), 0.35, 1.0)
blk = mat('black', (0.015, 0.015, 0.018), 0.38)
dgrey = mat('dgrey', (0.06, 0.065, 0.07), 0.4)
mgrey = mat('mgrey', (0.28, 0.29, 0.3), 0.45)
lgrey = mat('lgrey', (0.62, 0.63, 0.63), 0.45)
white = mat('white', (0.8, 0.8, 0.78), 0.4)
silver = mat('silver', (0.85, 0.85, 0.87), 0.22, 1.0)
brass = mat('brass', (0.8, 0.55, 0.2), 0.3, 1.0)
pcb = mat('pcb', (0.01, 0.17, 0.05), 0.35, coat=0.3)
relay_b = mat('relay', (0.02, 0.09, 0.55), 0.3, coat=0.4)
tb_green = mat('tbgreen', (0.02, 0.45, 0.08), 0.4)
tb_blue = mat('tbblue', (0.03, 0.2, 0.75), 0.4)
led_r = mat('ledr', (1, 0.05, 0.05), 0.2, emit=(1, 0.05, 0.03), es=6)
led_g = mat('ledg', (0.1, 1, 0.1), 0.2, emit=(0.1, 1, 0.1), es=5)
led_b = mat('ledb', (0.1, 0.3, 1), 0.2, emit=(0.1, 0.3, 1), es=5)
w_brown = mat('w_brown', (0.1, 0.035, 0.01), 0.3)
w_orange = mat('w_orange', (0.9, 0.3, 0.0), 0.3)
w_violet = mat('w_violet', (0.32, 0.04, 0.75), 0.3)
w_white = mat('w_white', (0.85, 0.85, 0.85), 0.3)
w_blue = mat('w_blue', (0.02, 0.12, 0.8), 0.3)
w_black = mat('w_black', (0.012, 0.012, 0.012), 0.3)
w_red = mat('w_red', (0.75, 0.02, 0.02), 0.3)

# ---------- background + enclosure
box('wall', (4000, 10, 2500), (0, 8, 600), wall, 0)
box('plate', (600, 3, 450), (0, 1.5, 225), plate, 0.5)
box('wallL', (3, 203, 450), (-308.5, -98.5, 225), ral, 0.5)
box('wallR', (3, 203, 450), (308.5, -98.5, 225), ral, 0.5)
box('top', (620, 203, 3), (0, -98.5, 451.5), ral, 0.5)
box('rimL', (14, 3, 450), (-301, -199, 225), ral, 0.5)
box('rimR', (14, 3, 450), (301, -199, 225), ral, 0.5)
box('rimT', (620, 3, 14), (0, -199, 444), ral, 0.5)
box('gasketL', (4, 1.5, 440), (-295, -200.5, 225), blk, 0.2)

# ---------- DIN rails
def rail(z, x0, x1):
    box('rail', (x1-x0, 7.5, 35), ((x0+x1)/2, -3.75, z), alu, 0.4)
    n = int((x1-x0)//25)
    for i in range(n):
        box('slot', (15, 0.6, 5.2), (x0+12+i*25, -7.6, z), alu_d, 0.1)
rail(330, -255, 15)
rail(130, -255, 250)

# ---------- cable duct
box('duct', (560, 40, 45), (0, -20, 235), lgrey, 0.8)
for i in range(44):
    box('dslit', (3.2, 0.8, 34), (-270+i*12.5, -40.4, 235), dgrey, 0.1)

# ---------- contactor (generic, unverified model)
CX = -40
box('ct_body', (45, 78, 85), (CX, -46.5, 330), dgrey, 1.2)
box('ct_cap', (45, 7, 85), (CX, -89, 330), mgrey, 1.2)
box('ct_label', (30, 1, 18), (CX, -92.8, 345), white, 0.2)
box('ct_btn', (14, 2, 10), (CX, -92.8, 312), blk, 0.4)
for dx in (-13, 0, 13):
    for zz, sgn in ((379.5, 1), (280.5, -1)):
        box('ct_tb', (10, 15, 6), (CX+dx, -25, zz), blk, 0.6)
        cyl('ct_scr', 3.2, 2.2, (CX+dx, -25, zz+sgn*3.5), silver, 'Z')
        box('ct_slot', (5, 0.8, 0.8), (CX+dx, -25, zz+sgn*4.7), blk, 0.05)
for dx in (-18.5, 18.5):
    box('ct_ctb', (7, 12, 5), (CX+dx, -62, 378), blk, 0.5)
    cyl('ct_cscr', 2.4, 2, (CX+dx, -62, 381.5), silver, 'Z')
A1 = (CX-18.5, -62, 383)
A2 = (CX+18.5, -62, 383)

# ---------- neutral terminal blocks
for i, x in enumerate((-8, 1)):
    box('nb', (8, 48, 50), (x, -26, 330), tb_blue, 0.5)
    cyl('nbs', 2.8, 2, (x, -26, 356), silver, 'Z')
NB = (-8, -26, 359)

# ---------- LED driver
DX = 150
box('drv', (160, 38, 52), (DX, -19, 330), alu, 1.2)
for i in range(17):
    box('rib', (2.5, 1.2, 46), (DX-60+i*7.5, -38.6, 330), alu_d, 0.2)
box('drv_label', (62, 0.6, 30), (DX+10, -39.4, 330), white, 0.1)
box('drv_led', (3, 1, 3), (DX-70, -39, 345), led_g, 0.1)
for x, side in ((DX-80, -1), (DX+80, 1)):
    box('drv_tb', (14, 30, 46), (x+side*7, -22, 330), tb_green if side == -1 else blk, 0.6)
    for zz in (340, 320):
        cyl('drv_scr', 3, 2, (x+side*7, -37.5, zz), silver, 'Y')
DRV_IN = [(DX-87, -39, 340), (DX-87, -39, 320)]
DRV_OUT = [(DX+87, -39, 340), (DX+87, -39, 320)]

# ---------- MCB (control circuit protection) + PSU
MX = -185
box('mcb', (18, 62, 90), (MX, -38.5, 130), white, 1.0)
box('mcb_h', (8, 14, 12), (MX, -66, 130), blk, 0.8)
for zz, sg in ((178, 1), (82, -1)):
    box('mcb_tb', (14, 12, 5), (MX, -30, zz), mgrey, 0.5)
    cyl('mcb_scr', 2.6, 2, (MX, -30, zz+sg*3.4), silver, 'Z')
MCB_TOP = (MX, -30, 182)
PX = -120
box('psu', (36, 58, 90), (PX, -36.5, 130), mgrey, 1.0)
box('psu_t', (30, 0.6, 40), (PX, -66, 135), white, 0.1)
box('psu_led', (3, 1, 3), (PX+9, -66, 160), led_g, 0.1)
for zz, sg in ((178, 1), (82, -1)):
    box('psu_tb', (30, 12, 5), (PX, -30, zz), tb_green, 0.5)
    for dx in (-8, 8):
        cyl('psu_scr', 2.6, 2, (PX+dx, -30, zz+sg*3.4), silver, 'Z')
PSU_OUT = [(PX-8, -30, 182), (PX+8, -30, 182)]

# ---------- Wi-Fi relay card (generic, dimensions approximate)
CXc, CZc = 96, 128
box('tray', (124, 8, 78), (CXc, -4, CZc), dgrey, 1.2)
for dx in (-52, 52):
    for dz in (-32, 32):
        cyl('standoff', 2.6, 8, (CXc+dx, -12, CZc+dz), white, 'Y', verts=20)
        cyl('tscrew', 2.2, 1.2, (CXc+dx, -9, CZc+dz+0), silver, 'Y', verts=16) if False else None
box('pcb', (112, 1.6, 66), (CXc, -16.8, CZc), pcb, 0.3)
RELAY_X = [CXc-42+i*22 for i in range(4)]
for x in RELAY_X:
    box('relay', (19, 15.5, 15.5), (x, -26.4, CZc-6), relay_b, 0.8)
    box('relay_lbl', (13, 0.4, 7), (x, -34.3, CZc-6), white, 0.1)
    box('tb4', (15, 10, 10), (x, -22.5, CZc+25), tb_green, 0.5)
    for dx in (-5, 0, 5):
        cyl('tbs', 1.9, 1.2, (x+dx, -27.8, CZc+25), silver, 'Y', verts=20)
    box('rled', (2, 1, 2), (x, -18, CZc+9), led_r, 0.1)
# ESP-01 module on header
box('esp_hdr', (26, 8, 5), (CXc+43, -21.5, CZc-12), blk, 0.3)
box('esp_pcb', (24, 1.2, 14), (CXc+43, -26, CZc-12), mat('espb', (0.02, 0.05, 0.12), 0.35), 0.3)
box('esp_shield', (12, 0.8, 11), (CXc+43+3, -27, CZc-12), silver, 0.2)
# status LEDs + supply terminal
for i, (lm, dz) in enumerate(((led_r, 0), (led_b, 0), (led_g, 0))):
    box('sled', (2.4, 1.2, 2.4), (CXc+22+i*6, -18, CZc-27), lm, 0.1)
box('supply_tb', (10, 10, 14), (CXc-50, -22.5, CZc-15), tb_green, 0.5)
SUP = [(CXc-50, -28.5, CZc-19), (CXc-50, -28.5, CZc-11)]
for p in SUP:
    cyl('sscr', 1.9, 1.2, p, silver, 'Y', verts=20)
# push buttons
for i in range(2):
    cyl('btn', 2.8, 2.5, (CXc+8+i*10, -19.5, CZc-27), blk, 'Y', verts=20)

CH1 = RELAY_X[0]
CH1_L = (CH1-5, -29, CZc+25)
CH1_R = (CH1+5, -29, CZc+25)

# ---------- door fragment (inner face towards camera), cut-away
phi = math.radians(26)
DC = Vector((-480, -250, 270))
Md = Matrix.Translation(DC*mm) @ Matrix.Rotation(phi, 4, 'Z')
def Wd(p):
    v = Md @ Vector((p[0]*mm, p[1]*mm, p[2]*mm))
    return (v.x/mm, v.y/mm, v.z/mm)
door_root = bpy.data.objects.new('door_root', None)
bpy.context.collection.objects.link(door_root)
door_root.matrix_world = Md
def dparent(ob):
    ob.parent = door_root
    ob.matrix_parent_inverse = Matrix.Identity(4)
    ob.matrix_basis = Matrix.Identity(4) @ ob.matrix_basis
    return ob
def dbox(name, size, loc, m, bevel=0.6):
    ob = box(name, size, (loc[0]+DC.x, loc[1]+DC.y, loc[2]+DC.z), m, bevel)
    ob.location = Vector((loc[0]*mm, loc[1]*mm, loc[2]*mm))
    ob.parent = door_root
    return ob
def dcyl(name, r, d, loc, m, axis='Y'):
    ob = cyl(name, r, d, (0, 0, 0), m, axis)
    ob.location = Vector((loc[0]*mm, loc[1]*mm, loc[2]*mm))
    ob.parent = door_root
    return ob

dbox('door', (340, 2, 280), (0, 0, 0), ral, 0.8)
dbox('door_flange', (340, 22, 2), (0, -11, 139), ral, 0.5)
dbox('door_flange_s', (2, 22, 280), (169, -11, 0), ral, 0.5)
SW_Z = 20
for sx in (-120, -40, 40):
    dbox('sw_body', (15, 28, 21), (sx, -15, SW_Z), blk, 0.8)
    dbox('sw_clip', (3, 12, 23.5), (sx+9, -8, SW_Z), dgrey, 0.3)
    for dz in (7, 0, -7):
        dbox('tab', (4.8, 10, 0.8), (sx, -34, SW_Z+dz), silver, 0.1)
        dbox('tab_hole', (1.6, 0.4, 0.9), (sx, -36.5, SW_Z+dz), blk, 0.05)
HX = 40
T_EL = Wd((HX, -39, SW_Z+7))
T_C = Wd((HX, -39, SW_Z))
T_OTO = Wd((HX, -39, SW_Z-7))
# door tab tags (sheet metal lug) near switches - small insulated lug in the 2 neighbour switches left empty

# ---------- wires (schematic colours)
r_c = 1.5
r_p = 2.6
# common -> coil A1
wire('w_common', [T_C, (-395, -300, 282), (-340, -268, 300), (-292, -222, 345), (-275, -130, 390), (-190, -45, 405),
                  (-80, -55, 398), A1], r_c, w_white)
# EL branch to MCB output (L)
wire('w_el', [T_EL, (-395, -296, 298), (-338, -264, 275), (-290, -222, 235), (-270, -120, 205), (-240, -45, 192),
              (-210, -28, 190), MCB_TOP], r_c, w_orange)
# OTO branch to relay channel 1 (right terminal) - along bottom
wire('w_oto', [T_OTO, (-395, -292, 272), (-340, -262, 200), (-292, -222, 110), (-275, -120, 70), (-200, -35, 62),
               (-20, -55, 70), (30, -50, 130), (CH1+12, -42, CZc+40), CH1_R], r_c, w_violet)
# L bus: MCB top -> relay COM (left terminal)
wire('w_L', [(MX+3, -30, 182), (-150, -36, 205), (-60, -45, 205), (0, -55, 190), (CH1-25, -45, CZc+45), CH1_L],
     r_c, w_brown)
# neutral to coil A2
wire('w_N', [A2, (CX+30, -65, 395), (NB[0]-3, -45, 395), NB], r_c, w_blue)
# 12V (voltage to be verified) PSU -> card supply
wire('w_psu_p', [PSU_OUT[0], (-100, -45, 195), (-20, -70, 170), (CXc-70, -45, CZc-10), SUP[0]], 1.3, w_red)
wire('w_psu_n', [PSU_OUT[1], (-92, -50, 190), (-12, -75, 165), (CXc-64, -50, CZc-18), SUP[1]], 1.3, w_black)
# power wires: contactor bottom -> driver input (thick, black)
bot = [(CX-13, -25, 274), (CX, -25, 274)]
wire('w_pw1', [bot[1], (CX+2, -30, 262), (20, -48, 270), (DX-110, -52, 300), DRV_IN[1]], r_p, w_black)
wire('w_pw2', [bot[0], (CX-14, -34, 260), (10, -58, 262), (DX-115, -62, 295), DRV_IN[0]], r_p, w_brown)
# power into contactor from above
for dx, m in ((-13, w_brown), (0, w_black)):
    wire('w_feed', [(CX+dx, -25, 386), (CX+dx, -25, 410), (CX+dx+4, -20, 440), (CX+dx+4, -20, 470)], r_p, m)
# driver output (LED strip direction)
wire('w_out1', [DRV_OUT[0], (DX+110, -48, 340), (DX+150, -60, 230), (DX+190, -70, 120), (DX+220, -80, 20)], 1.8, w_red)
wire('w_out2', [DRV_OUT[1], (DX+115, -52, 320), (DX+158, -64, 225), (DX+198, -74, 115), (DX+228, -84, 15)], 1.8, w_black)

# ---------- lights + camera
area_light('key', (-100, -900, 700), (0, 0, 250), 900, 45)
area_light('fill', (500, -800, 300), (0, 0, 250), 900, 16, (1, 0.96, 0.9))
area_light('top', (0, -300, 520), (0, -60, 280), 500, 12)
cam = camera((-200, -1050, 300), (-200, 0, 255), 30)
setup_render(sc, W, H, S, OUT)
sc.view_settings.exposure = -0.9

anch = {
    'door_switch': Wd((HX, -39, SW_Z)),
    'tab_el': T_EL, 'tab_c': T_C, 'tab_oto': T_OTO,
    'contactor': (CX, -93, 335), 'coil': A1,
    'card': (CXc, -34, CZc-6), 'ch1': (CH1, -29, CZc+25),
    'driver': (DX, -39, 330), 'mcb': (MX, -66, 150), 'psu': (PX, -66, 120),
    'power_wire': (20, -48, 270), 'led_out': (DX+190, -70, 120),
    'neutral': NB, 'supply': SUP[0],
}
json.dump(project(sc, cam, anch), open(OUT.replace('.png', '.json'), 'w'))
bpy.ops.render.render(write_still=True)
print('done')
