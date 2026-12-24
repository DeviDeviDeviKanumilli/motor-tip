import bpy,math,json,sys
from mathutils import Vector
from pathlib import Path
D=Path('TRAZE-Lite').resolve()
folder=""
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.render.engine='CYCLES'
scene.cycles.samples=3;scene.cycles.use_denoising=True
scene.cycles.max_bounces=5
scene.render.resolution_x=1480;scene.render.resolution_y=1150
scene.render.resolution_percentage=100
scene.view_settings.view_transform='AgX'
scene.view_settings.look='AgX - Medium High Contrast'
world=bpy.data.worlds.new('Studio');scene.world=world;world.use_nodes=True
world.node_tree.nodes['Background'].inputs[0].default_value=(.56,.59,.65,1)
world.node_tree.nodes['Background'].inputs[1].default_value=.32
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
light(-160,-350,540,610,5300000,(1,.94,.87))
light(65,400,350,510,4200000,(.80,.92,1))
light(420,160,330,400,3500000,(.88,.94,1))
light(-420,80,145,235,1880000,(1,.88,.75))
bpy.ops.object.camera_add();cam=bpy.context.object;scene.camera=cam;cam.data.type='ORTHO';cam.data.clip_end=3000
pal=json.loads((D/'Meshes'/folder/'colors.json').read_text())

objects={}
for f in sorted((D/'Meshes'/folder).glob('*.stl')):
 bpy.ops.wm.stl_import(filepath=str(f))
 o=bpy.context.object;o.name=f.stem;objects[f.stem]=o;n=f.stem.removeprefix('half_');c=pal[n]
 metal=c in ['#98A7B4','#DDA150','#71889B']
 m=mat(n,c,.78 if metal else .09,.26 if metal else .43)
 b=m.node_tree.nodes['Principled BSDF']
 if n=='Screen':
  b.inputs['Roughness'].default_value=.2
 if n in ('Clear_cover','Gauge_window'):
  b.inputs['Transmission Weight'].default_value=.87;b.inputs['Roughness'].default_value=.07
 if n.startswith('Lamp'):
  b.inputs['Emission Color'].default_value=(1,.65,.25,1);b.inputs['Emission Strength'].default_value=1.7
 if n in ('Monocoque','Lift_off_cover','Deck','Panel') or n.startswith(('Edge_guard','Corner_cap','Overmold')):
  b.inputs['Roughness'].default_value=.47
  b.inputs['Metallic'].default_value=.12 if n in ('Monocoque','Lift_off_cover') else .0
  nodes=m.node_tree.nodes;links=m.node_tree.links
  tex=nodes.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=360
  bump=nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.18;bump.inputs['Distance'].default_value=.08
  links.new(tex.outputs['Fac'],bump.inputs['Height']);links.new(bump.outputs['Normal'],b.inputs['Normal'])
 if n=='Screen':
  b.inputs['Roughness'].default_value=.14
 if n.startswith(('Badge_','Flash_','Pivot_')):
  b.inputs['Metallic'].default_value=.5
  b.inputs['Roughness'].default_value=.26
 o.data.materials.append(m)
 o.data.set_sharp_from_angle(angle=.54)
 for p in o.data.polygons:p.use_smooth=True
bpy.ops.mesh.primitive_plane_add(size=6000,location=(0,0,-10.01))
floor=bpy.context.object;floor.data.materials.append(mat('Sweep','#7D8086',0,.62))
def shot(name,visible,at,offset,scale):
 for n,o in objects.items():o.hide_render=n not in visible;o.hide_set(o.hide_render)
 cam.location=Vector(at)+Vector(offset);aim(cam,at);cam.data.ortho_scale=scale
 scene.render.filepath=str(D/'Views'/(name+'.png'))
 bpy.ops.render.render(write_still=True)
import csv
groups=json.load(open(D/'Meshes/groups.json'))
cfg=json.load(open(D/'Source/parameters.json'))
packed=[n for n in pal if n in groups and groups[n]!='Span']
shot('Stowed',packed,(-23,-14,123),(900,575,588),680)
shot('Access',[n for n in packed if groups[n] not in ['Lid','Grip']],(-25,-14,98),(475,120,1180),704)
for n,o in objects.items():
 if groups[n]=='Tip':o.location+=Vector((322+cfg['exposed_link'],-cfg['rack_axis_y'],cfg['nozzle_height']-cfg['rack_axis_z']))
active=[n for n in groups if n!='Port_dust_cap' and groups[n]!='Restraint']
scene.render.resolution_x=1800;scene.render.resolution_y=1090
shot('System',active,(166,0,114),(710,1080,585),1090)
shot('Exposed',[n for n in active if groups[n] not in ('Lid','Grip','Case','Chamber','Pressure_control','Stow') and not n.startswith(('Inversion_skin','Run_Inversion_skin','Seam_','Run_Seam_','Pouch_','Run_Pouch_','Motor_cradle','Roller_shell'))],(196,0,73),(285,1280,745),1050)
