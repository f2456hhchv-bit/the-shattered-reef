import sys;from shots import *
out,f0,f1,w,spp,sub=sys.argv[1],*map(int,sys.argv[2:7]);os.makedirs(out,exist_ok=True)
for f in range(f0,f1+1):
    for k in range(sub):
        p=f'{out}/{f:04d}_{k}.png'
        if os.path.exists(p):continue
        t=time.time();s=scene(w,w*16//9,spp);s.cycles.seed=f*10+k;s.cycles.denoising_prefilter='ACCURATE';s.cycles.denoising_input_passes='RGB_ALBEDO_NORMAL';lamp((f+(k-(sub-1)/2)/sub*.5)/24,s);s.render.filepath=p[:-4];s.render.image_settings.color_depth='16';bpy.ops.render.render(write_still=True);print('FRAME',f,k,round(time.time()-t,1),flush=True)
