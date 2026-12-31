# photographed materials (Poly Haven, CC0) laid on by box projection; replaces the procedural look
TXD='/tmp/n4/tex/'
def pbr(n,tex,size=1.,tint=(1,1,1),k=1.,rough=(.0,1.),bump=.35,sat=1.,rot=0,metal=0,coat=0,dirt=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links;b=N['Principled BSDF'];co=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/size,)*3;mp.inputs['Rotation'].default_value=rot if isinstance(rot,tuple) else (0,0,rot);L.new(co.outputs['Object'],mp.inputs[0])
    def im(kind,cs):
        for e in('jpg','png'):
            p=f'{TXD}{tex}_{kind}.{e}'
            if os.path.exists(p):
                i=N.new('ShaderNodeTexImage');i.image=bpy.data.images.load(p,check_existing=True);i.image.colorspace_settings.name=cs;i.projection='BOX';i.projection_blend=.25;L.new(mp.outputs[0],i.inputs[0]);return i.outputs[0]
    c=im('diff','sRGB');h=N.new('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=sat;h.inputs['Value'].default_value=k;L.new(c,h.inputs['Color']);x=N.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;L.new(h.outputs[0],x.inputs[6]);x.inputs[7].default_value=(*tint,1);out=x.outputs[2]
    if dirt:   # large soft stains so nothing repeats like a tile
        z=N.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=.55/size;z.inputs['Detail'].default_value=3;L.new(co.outputs['Object'],z.inputs[0]);r=N.new('ShaderNodeMapRange');r.inputs[1].default_value=.35;r.inputs[2].default_value=.7;r.inputs[3].default_value=1-dirt;r.inputs[4].default_value=1;L.new(z.outputs[0],r.inputs[0]);y=N.new('ShaderNodeMix');y.data_type='RGBA';y.blend_type='MULTIPLY';y.inputs[0].default_value=1;L.new(out,y.inputs[6]);L.new(r.outputs[0],y.inputs[7]);out=y.outputs[2]
    L.new(out,b.inputs['Base Color']);b.inputs['Metallic'].default_value=metal
    g=im('rough','Non-Color')
    if g:r=N.new('ShaderNodeMapRange');r.inputs[3].default_value,r.inputs[4].default_value=rough;L.new(g,r.inputs[0]);L.new(r.outputs[0],b.inputs['Roughness'])
    else:b.inputs['Roughness'].default_value=rough[1]
    q=im('disp','Non-Color') or c;p=N.new('ShaderNodeBump');p.inputs['Strength'].default_value=bump;p.inputs['Distance'].default_value=.02*size;L.new(q,p.inputs['Height']);L.new(p.outputs[0],b.inputs['Normal'])
    if coat:b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.12
    return m
