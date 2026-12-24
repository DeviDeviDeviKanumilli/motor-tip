import bpy,math,json,sys
from mathutils import Vector
from pathlib import Path
D=Path('TRAZE-D').resolve()
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.render.engine='CYCLES'
scene.cycles.samples=12;scene.cycles.use_denoising=True
scene.cycles.max_bounces=5
scene.render.resolution_x=1750;scene.render.resolution_y=800
scene.render.resolution_percentage=100
scene.view_settings.view_transform='AgX'
scene.view_settings.look='AgX - Medium High Contrast'
world=bpy.data.worlds.new('Studio');scene.world=world;world.use_nodes=True
world.node_tree.nodes['Background'].inputs[0].default_value=(.68,.76,.86,1)
world.node_tree.nodes['Background'].inputs[1].default_value=.46
def mat(name,color,metal=.0,rough=.36):
 m=bpy.data.materials.new(name);m.use_nodes=True
 b=m.node_tree.nodes.get('Principled BSDF')
 b.inputs['Base Color'].default_value=tuple((int(color[i:i+2],16)/255)**2.2 for i in (1,3,5))+(1,)
 b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
 return m
def aim(o,at):o.rotation_euler=(Vector(at)-o.location).to_track_quat('-Z','Y').to_euler()
def light(x,y,z,size,power,c):
 bpy.ops.object.light_add(type='AREA',location=(x,y,z))
 o=bpy.context.object;o.data.energy=power;o.data.shape='RECTANGLE';o.data.size=size;o.data.size_y=size*.36;o.data.color=c;aim(o,(-10,0,0))
light(-20,-95,150,210,360000,(1,.94,.87))
light(15,120,92,160,440000,(.80,.92,1))
light(155,-20,28,85,110000,(.95,.98,1))
bpy.ops.object.camera_add();cam=bpy.context.object;scene.camera=cam;cam.data.type='ORTHO';cam.data.clip_end=1400
pal=json.loads((D/'Source/palette.json').read_text())
inside=json.loads((D/'Source/inside.json').read_text())
objects={}
for f in sorted((D/'Meshes').glob('*.stl')):
 bpy.ops.wm.stl_import(filepath=str(f))
 o=bpy.context.object;o.name=f.stem;objects[f.stem]=o;n=f.stem.removeprefix('half_');c=pal[n]
 metal=c in ['#98A7B4','#DDA150','#71889B']
 m=mat(n,c,.78 if metal else .09,.26 if metal else .43)
 b=m.node_tree.nodes['Principled BSDF']
 if n=='Clear_window':
  b.inputs['Transmission Weight'].default_value=.87;b.inputs['Roughness'].default_value=.07
 if n.startswith('Lamp'):
  b.inputs['Emission Color'].default_value=(1,.65,.25,1);b.inputs['Emission Strength'].default_value=1.7
 if c=='#DB602B':
  nodes=m.node_tree.nodes;links=m.node_tree.links
  tex=nodes.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=180
  bump=nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.26;bump.inputs['Distance'].default_value=.08
  links.new(tex.outputs['Fac'],bump.inputs['Height']);links.new(bump.outputs['Normal'],b.inputs['Normal'])
 o.data.materials.append(m)
 o.data.set_sharp_from_angle(angle=.54)
 for p in o.data.polygons:p.use_smooth=True
 if not n.startswith(('TX_lead','Motor_lead','Pouch','Folded','Seam','Inversion','Gather')):
  md=o.modifiers.new('Render edge highlights','BEVEL');md.width=.10;md.segments=3;md.limit_method='ANGLE';md.angle_limit=.55;md.harden_normals=True
bpy.ops.mesh.primitive_plane_add(size=2200,location=(0,0,-19.13))
floor=bpy.context.object;floor.data.materials.append(mat('Sweep','#C3CCD0',0,.62))
def shot(name,visible,at,offset,scale):
 for n,o in objects.items():o.hide_render=n not in visible;o.hide_set(o.hide_render)
 cam.location=Vector(at)+Vector(offset);aim(cam,at);cam.data.ortho_scale=scale
 scene.render.filepath=str(D/'Views'/(name+'.png'))
 bpy.ops.render.render(write_still=True)
# Ink on the outer shell is a rendering finish only.
bpy.ops.object.text_add()
text=bpy.context.object
text.data.body='TRAZE'
text.data.font=bpy.data.fonts.load('/System/Library/Fonts/Supplemental/Arial Bold Italic.ttf')
text.data.align_x='CENTER';text.data.align_y='CENTER';text.data.size=6.6;text.data.space_character=1.24
bpy.ops.object.convert(target='MESH')
import bmesh
bm=bmesh.new()
bm.from_mesh(text.data)
bmesh.ops.triangulate(bm,faces=list(bm.faces))
bmesh.ops.subdivide_edges(bm,edges=list(bm.edges),cuts=5,use_grid_fill=True)
bm.to_mesh(text.data)
bm.free()
for v in text.data.vertices:
 x,y,z=v.co;a=.47+y/19.05
 v.co=(23+x,-19.095*math.cos(a),19.095*math.sin(a))
text.data.materials.append(mat('Ink','#15343B',.15,.3))
def tick(x,theta,l,w,col):
 verts=[]
 for j in range(121):
  a=theta+j*w/120
  for q in (0,1):verts.append((x+q*l,-19.08*math.cos(a),19.08*math.sin(a)))
 me=bpy.data.meshes.new('mark');me.from_pydata(verts,[],[(i,i+1,i+3,i+2) for i in range(0,240,2)])
 item=bpy.data.objects.new('mark',me);scene.collection.objects.link(item);me.materials.append(mat('accent',col))
 return item
marks=[text,tick(7,.36,1.2,.22,'#EB5C1B'),tick(8.8,.36,.55,.22,'#EB5C1B'),tick(42,.0,.7,math.tau,'#20393F')]
shot('Exterior',pal,(-13,0,0),(162,-264,140),237)
for o in marks:o.hide_render=True
shot('Cutaway',[n for n in inside if n not in ['Collar_lower','Idler_M05_16T','Roller_M05_16T_0','Roller_M05_16T_1']],(-16,0,0),(19,-120,360),242)
shot('Gearbox',[n for n in inside if not n.startswith(('half_Inversion','half_Pouch','half_Seam','half_TX','Cartridge','Collar','PCB'))],(-32,-4,2),(27,-110,220),67)
offsets=json.loads((D/'Source/offsets.json').read_text())
for key,loc in offsets.items():objects[key].location=loc
floor.location.z=-70
for ob in scene.objects:
 if ob.type=='LIGHT':
  ob.location.x+=65;ob.location.z+=100;ob.data.energy*=2;ob.data.size*=1.5
  aim(ob,(85,0,0))
shot('Exploded',offsets,(84,0,-6),(80,-380,197),439)
