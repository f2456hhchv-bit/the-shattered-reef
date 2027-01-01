import sys;from shots import *
def go(tag,frames,w,spp,fixed,sub,box=(.30,.62,.50,.72)):
    os.makedirs('ab/'+tag,exist_ok=True);t0=time.time()
    for f in frames:
        for k in range(sub):
            s=scene(w,w*16//9,spp);s.cycles.seed=7 if fixed else f*10+k;s.cycles.denoising_prefilter='ACCURATE';s.cycles.denoising_input_passes='RGB_ALBEDO_NORMAL';s.render.use_border=True;s.render.use_crop_to_border=True;s.render.border_min_x,s.render.border_max_x,s.render.border_min_y,s.render.border_max_y=box;lamp((f+(k-(sub-1)/2)/sub*.5)/24,s);s.render.filepath=f'ab/{tag}/{f:03d}_{k}.png';s.render.image_settings.color_depth='16';bpy.ops.render.render(write_still=True)
    print('DONE',tag,round((time.time()-t0)/len(frames),1),'s/frame',flush=True)
F=range(100,105)
go('a_old',F,360,14,False,1);go('b_fixed',F,360,14,True,1);go('c_more',F,360,80,False,1);go('d_sub',F,360,28,False,3);go('e_subfix',F,360,28,True,3)
