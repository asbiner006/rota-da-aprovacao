# -*- coding: utf-8 -*-
"""
Profa. Sofia - personagem animada do Rota da Aprovacao (aba Filosofia)

COMO USAR (Blender 4.x ou 5.x):
 1. Abra o Blender.
 2. Clique na aba "Scripting" (no topo).
 3. Clique em "Open", escolha este arquivo (sofia_blender.py) e clique em "Run Script" (botao de play).
 4. Espere: o Blender monta a cena e renderiza 3 videos curtos. A tela pode parecer travada por alguns minutos.
 5. Os arquivos ficam na pasta  Videos/filosofia  (dentro da sua pasta de usuario):
       sofia-parada.mp4   sofia-fala.mp4   sofia-ri.mp4   sofia.blend
 6. No GitHub (repositorio rota-da-aprovacao): "Add file" > "Upload files" e arraste a PASTA "filosofia" inteira.
    O site passa a usar os videos sozinho no lugar do desenho.

Para so montar a cena sem renderizar (para mexer no personagem), mude RENDERIZAR para False.
"""
import bpy, math, os, random

RENDERIZAR = True
TAM = 720          # resolucao (quadrado)
FPS = 24
SEG = 4            # segundos de cada video (loop)
AMOSTRAS = 16      # qualidade do Eevee (mais = mais lento)

home = os.path.expanduser('~')
videos = os.path.join(home, 'Videos')
OUT = os.path.join(videos if os.path.isdir(videos) else home, 'filosofia')
os.makedirs(OUT, exist_ok=True)
random.seed(7)

# ---------- cena limpa ----------
if bpy.context.object and bpy.context.object.mode != 'OBJECT':
    bpy.ops.object.mode_set(mode='OBJECT')
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
for col in (bpy.data.meshes, bpy.data.materials, bpy.data.curves, bpy.data.cameras, bpy.data.lights):
    for d in list(col):
        if d.users == 0:
            col.remove(d)
scene = bpy.context.scene
scene.frame_set(1)
scene.render.fps = FPS
N = FPS * SEG
TRECHOS = {'parada': 1, 'fala': N + 1, 'ri': 2 * N + 1}

def mat(nome, cor, rough=0.6, emissao=0.0):
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    b = m.node_tree.nodes.get('Principled BSDF')
    if b:
        b.inputs['Base Color'].default_value = (*cor, 1)
        b.inputs['Roughness'].default_value = rough
        if emissao:
            for nome_in in ('Emission Color', 'Emission'):
                if nome_in in b.inputs:
                    b.inputs[nome_in].default_value = (*cor, 1)
                    break
            if 'Emission Strength' in b.inputs:
                b.inputs['Emission Strength'].default_value = emissao
    return m

def cor(h):
    h = h.lstrip('#')
    return tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4))

M = {
    'pele': mat('pele', cor('#d39b6f'), .55), 'pele2': mat('pele2', cor('#c68a5e'), .55),
    'cabelo': mat('cabelo', cor('#3b2314'), .7), 'roxo': mat('roxo', cor('#7048e8'), .7),
    'branco': mat('branco', cor('#f8f9fa'), .6), 'olho': mat('olho', cor('#1a1a1a'), .3),
    'brilho': mat('brilho', (1, 1, 1), .2, 2.0), 'oculos': mat('oculos', cor('#5f3dc4'), .3),
    'boca': mat('boca', cor('#7a2e2e'), .5), 'bochecha': mat('bochecha', cor('#f08c8c'), .8),
    'ouro': mat('ouro', cor('#ffd43b'), .25), 'pedra': mat('pedra', cor('#f1e3c8'), .8),
    'parede': mat('parede', cor('#ffe8cc'), .9), 'piso': mat('piso', cor('#c9a57a'), .8),
    'quadro': mat('quadro', cor('#2f4a3a'), .9), 'madeira': mat('madeira', cor('#8a5a2b'), .7),
    'giz': mat('giz', cor('#fff9db'), .9, 0.4), 'vara': mat('vara', cor('#8d5a32'), .6),
}

def obj_ativo():
    return bpy.context.active_object

def esfera(nome, loc, esc, m, seg=32):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, location=loc)
    o = obj_ativo(); o.name = nome; o.scale = esc; o.data.materials.append(M[m])
    bpy.ops.object.shade_smooth(); return o

def cilindro(nome, loc, r, h, m, rot=(0, 0, 0), r2=None):
    if r2 is None:
        bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=r, depth=h, location=loc, rotation=rot)
    else:
        bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=r, radius2=r2, depth=h, location=loc, rotation=rot)
    o = obj_ativo(); o.name = nome; o.data.materials.append(M[m])
    bpy.ops.object.shade_smooth(); return o

def cubo(nome, loc, esc, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot)
    o = obj_ativo(); o.name = nome; o.scale = esc; o.data.materials.append(M[m]); return o

def vazio(nome, loc):
    bpy.ops.object.empty_add(location=loc)
    o = obj_ativo(); o.name = nome; return o

def filho(o, pai):
    mw = o.matrix_world.copy(); o.parent = pai; o.matrix_world = mw

# ---------- cenario: liceu grego ----------
cubo('piso', (0, 1, -0.05), (8, 6, .05), 'piso')
cubo('parede', (0, 3.2, 3), (8, .1, 3.2), 'parede')
for x in (-3.1, 3.1):
    cilindro('coluna', (x, 2.6, 2.2), .32, 4.4, 'pedra')
    cubo('capitel', (x, 2.6, 4.5), (.48, .48, .12), 'pedra')
    cubo('base', (x, 2.6, .08), (.48, .48, .08), 'pedra')
cubo('friso', (0, 2.6, 4.75), (3.7, .5, .14), 'pedra')
bpy.ops.mesh.primitive_cone_add(vertices=3, radius1=4.2, depth=.9, location=(0, 2.6, 5.35), rotation=(math.radians(90), 0, 0))
o = obj_ativo(); o.name = 'fronton'; o.scale = (1, .35, 1); o.data.materials.append(M['pedra'])
# lousa ao fundo
cubo('lousa_moldura', (1.55, 3.05, 2.45), (1.05, .05, .72), 'madeira')
cubo('lousa', (1.55, 3.0, 2.45), (.97, .05, .64), 'quadro')
bpy.ops.object.text_add(location=(.98, 2.93, 2.78), rotation=(math.radians(90), 0, 0))
t = obj_ativo(); t.name = 'texto1'; t.data.body = 'Penso,\nlogo existo'; t.data.size = .17; t.data.materials.append(M['giz'])
bpy.ops.object.text_add(location=(.98, 2.93, 2.05), rotation=(math.radians(90), 0, 0))
t = obj_ativo(); t.name = 'texto2'; t.data.body = 'Sapere aude!'; t.data.size = .13; t.data.materials.append(M['giz'])

# ---------- Profa. Sofia ----------
raiz = vazio('Sofia', (0, 0, 0))
corpo = cilindro('tronco', (0, 0, 1.0), .62, 1.7, 'roxo', r2=.38)
corpo.scale = (1, .7, 1)
faixa = cubo('faixa', (-.08, -.42, 1.25), (.12, .03, .8), 'branco', rot=(0, math.radians(-28), 0))
gola = cubo('gola', (0, -.33, 1.78), (.2, .04, .14), 'branco', rot=(0, 0, math.radians(45)))
pescoco = cilindro('pescoco', (0, 0, 1.95), .13, .3, 'pele2')
for o in (faixa, gola, pescoco):
    filho(o, corpo)
filho(corpo, raiz)
for x in (-.2, .2):
    s_ = esfera('sapato', (x, -.18, .1), (.15, .24, .09), 'cabelo', 16); filho(s_, raiz)

cabeca = vazio('cabeca', (0, 0, 2.05))
filho(cabeca, raiz)
partes = [
    esfera('rosto', (0, 0, 2.52), (.52, .48, .6), 'pele'),
    esfera('cabelo_tras', (0, .16, 2.62), (.58, .52, .62), 'cabelo'),
    esfera('franja', (0, -.12, 2.98), (.5, .36, .2), 'cabelo'),
    esfera('coque', (0, .12, 3.28), (.26, .26, .26), 'cabelo'),
    esfera('orelha_e', (-.52, 0, 2.5), (.08, .06, .12), 'pele2'),
    esfera('orelha_d', (.52, 0, 2.5), (.08, .06, .12), 'pele2'),
    esfera('brinco_e', (-.53, -.02, 2.34), (.045, .045, .045), 'ouro', 16),
    esfera('brinco_d', (.53, -.02, 2.34), (.045, .045, .045), 'ouro', 16),
    esfera('nariz', (0, -.48, 2.45), (.06, .05, .07), 'pele2', 16),
    esfera('bochecha_e', (-.3, -.39, 2.36), (.09, .03, .05), 'bochecha', 16),
    esfera('bochecha_d', (.3, -.39, 2.36), (.09, .03, .05), 'bochecha', 16),
]
olhos = []
for x in (-.18, .18):
    olhos.append(esfera('olho', (x, -.44, 2.6), (.065, .04, .075), 'olho', 16))
    partes.append(esfera('brilho', (x + .02, -.48, 2.63), (.018, .01, .018), 'brilho', 8))
    bpy.ops.mesh.primitive_torus_add(major_radius=.15, minor_radius=.018, location=(x, -.5, 2.6), rotation=(math.radians(90), 0, 0))
    g = obj_ativo(); g.name = 'oculos'; g.scale = (1, 1.15, 1); g.data.materials.append(M['oculos']); partes.append(g)
    partes.append(cubo('sobrancelha', (x, -.47, 2.82), (.11, .015, .02), 'cabelo', rot=(0, math.radians(-8 if x < 0 else 8), 0)))
partes.append(cilindro('ponte', (0, -.52, 2.62), .015, .07, 'oculos', rot=(0, math.radians(90), 0)))
partes += olhos
boca = {
    'fechada': cubo('boca_fechada', (0, -.44, 2.27), (.1, .02, .015), 'boca'),
    'media': esfera('boca_media', (0, -.43, 2.27), (.08, .03, .05), 'boca', 16),
    'aberta': esfera('boca_aberta', (0, -.42, 2.26), (.1, .035, .08), 'boca', 16),
    'riso': esfera('boca_riso', (0, -.42, 2.26), (.15, .04, .085), 'boca', 16),
}
partes += list(boca.values())
for p in partes:
    filho(p, cabeca)

# braco direito (aponta) e esquerdo
ombro_d = vazio('ombro_d', (.55, 0, 1.68)); filho(ombro_d, raiz)
braco_d = cilindro('braco_d', (.55, 0, 1.25), .12, .8, 'roxo'); filho(braco_d, ombro_d)
mao_d = esfera('mao_d', (.55, 0, .82), (.11, .11, .11), 'pele2', 16); filho(mao_d, ombro_d)
vara = cilindro('vara', (.55, -.05, .5), .02, .7, 'vara'); filho(vara, ombro_d)
ombro_e = vazio('ombro_e', (-.55, 0, 1.68)); filho(ombro_e, raiz)
braco_e = cilindro('braco_e', (-.55, 0, 1.25), .12, .8, 'roxo'); filho(braco_e, ombro_e)
mao_e = esfera('mao_e', (-.55, 0, .82), (.11, .11, .11), 'pele2', 16); filho(mao_e, ombro_e)

# ---------- camera e luz ----------
bpy.ops.object.camera_add(location=(0, -5.9, 2.25), rotation=(math.radians(90), 0, 0))
cam = obj_ativo(); cam.data.lens = 50; scene.camera = cam
bpy.ops.object.light_add(type='AREA', location=(-2.5, -4, 4.5)); l = obj_ativo(); l.data.energy = 420; l.data.size = 4; l.rotation_euler = (math.radians(50), 0, math.radians(-30))
bpy.ops.object.light_add(type='AREA', location=(3, -3.5, 3)); l = obj_ativo(); l.data.energy = 170; l.data.size = 4; l.rotation_euler = (math.radians(60), 0, math.radians(35))
bpy.ops.object.light_add(type='AREA', location=(0, 1.5, 4.5)); l = obj_ativo(); l.data.energy = 160; l.data.size = 3; l.rotation_euler = (math.radians(-40), 0, 0)
if scene.world is None:
    scene.world = bpy.data.worlds.new('mundo')
scene.world.use_nodes = True
bg = scene.world.node_tree.nodes.get('Background')
if bg:
    bg.inputs[0].default_value = (*cor('#ffd8a8'), 1); bg.inputs[1].default_value = .3

# ---------- animacao ----------
prefs = bpy.context.preferences.edit
def chave(o, prop, f, val, interp='BEZIER'):
    prefs.keyframe_new_interpolation_type = interp
    setattr(o, prop, val)
    o.keyframe_insert(data_path=prop, frame=f)

ESC_BOCA = {k: tuple(v.scale) for k, v in boca.items()}
def boca_em(nome, f):
    for k, o in boca.items():
        chave(o, 'scale', f, ESC_BOCA[k] if k == nome else (0, 0, 0), 'CONSTANT')

def piscar(f0):
    for o in olhos:
        sx, sy, sz = .065, .04, .075
        chave(o, 'scale', f0, (sx, sy, sz)); chave(o, 'scale', f0 + 2, (sx, sy, .008)); chave(o, 'scale', f0 + 4, (sx, sy, sz))

def respirar(ini):
    for f, s in ((ini, 1.0), (ini + N // 2, 1.015), (ini + N, 1.0)):
        chave(corpo, 'scale', f, (1, .7, s))

def bracos(ini, poses):
    # poses: lista de (frame relativo, rot_d, rot_e) em graus (rotacao em Y)
    for fr, rd, re_ in poses:
        chave(ombro_d, 'rotation_euler', ini + fr, (0, math.radians(-rd), 0))
        chave(ombro_e, 'rotation_euler', ini + fr, (0, math.radians(-re_), 0))

# 1) parada
i = TRECHOS['parada']
boca_em('fechada', i); respirar(i); piscar(i + 50)
bracos(i, [(0, 8, -8), (N // 2, 10, -10), (N, 8, -8)])
for f, r in ((i, 0), (i + N // 2, 2), (i + N, 0)):
    chave(cabeca, 'rotation_euler', f, (0, math.radians(r), 0))

# 2) fala
i = TRECHOS['fala']
respirar(i); piscar(i + 30); piscar(i + 80)
f = i
while f < i + N - 3:
    boca_em(random.choice(['media', 'aberta', 'media', 'fechada', 'aberta']), f)
    f += random.choice([3, 4, 4, 5])
boca_em('fechada', i + N - 2)
bracos(i, [(0, 8, -8), (20, 70, -12), (44, 95, -8), (70, 60, -14), (N, 8, -8)])
for fr, rx, ry in ((0, 0, 0), (16, 4, 3), (34, -2, -3), (52, 3, 2), (72, -2, -2), (N, 0, 0)):
    chave(cabeca, 'rotation_euler', i + fr, (math.radians(rx), math.radians(ry), 0))

# 3) ri
i = TRECHOS['ri']
boca_em('riso', i); respirar(i)
for o in olhos:
    chave(o, 'scale', i - 1, (.065, .04, .075))
    chave(o, 'scale', i, (.065, .04, .03)); chave(o, 'scale', i + N, (.065, .04, .03))
for k in range(0, N + 1, 6):
    ang = 7 if (k // 6) % 2 == 0 else -7
    chave(cabeca, 'rotation_euler', i + k, (0, math.radians(ang if k not in (0, N) else 0), 0))
    chave(raiz, 'location', i + k, (0, 0, .04 if (k // 6) % 2 == 0 and k not in (0, N) else 0))
bracos(i, [(0, 8, -8), (12, 30, -30), (N - 12, 30, -30), (N, 8, -8)])
prefs.keyframe_new_interpolation_type = 'BEZIER'

# ---------- render ----------
r = scene.render
for eng in ('BLENDER_EEVEE_NEXT', 'BLENDER_EEVEE'):
    try:
        r.engine = eng; break
    except Exception:
        pass
try:
    scene.eevee.taa_render_samples = AMOSTRAS
except Exception:
    pass
try:
    scene.view_settings.view_transform = 'Standard'
    scene.view_settings.exposure = -0.35
except Exception:
    pass
r.resolution_x = r.resolution_y = TAM
r.resolution_percentage = 100
try:
    r.image_settings.media_type = 'VIDEO'
except Exception:
    pass
try:
    r.image_settings.file_format = 'FFMPEG'
except Exception as e:
    print('Nao consegui escolher video MP4 nesta versao do Blender:', e)
r.ffmpeg.format = 'MPEG4'
r.ffmpeg.codec = 'H264'
try:
    r.ffmpeg.constant_rate_factor = 'MEDIUM'
    r.ffmpeg.ffmpeg_preset = 'GOOD'
except Exception:
    pass
r.ffmpeg.audio_codec = 'NONE'

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, 'sofia.blend'))

if RENDERIZAR:
    for nome, ini in TRECHOS.items():
        scene.frame_start = ini
        scene.frame_end = ini + N - 1
        prefixo = os.path.join(OUT, 'tmp_' + nome + '_')
        r.filepath = prefixo
        bpy.ops.render.render(animation=True)
        feitos = [x for x in os.listdir(OUT) if x.startswith('tmp_' + nome + '_') and x.endswith('.mp4')]
        if feitos:
            destino = os.path.join(OUT, 'sofia-' + nome + '.mp4')
            if os.path.exists(destino):
                os.remove(destino)
            os.rename(os.path.join(OUT, feitos[0]), destino)
            print('OK:', destino)
    print('Pronto! Videos em:', OUT)
