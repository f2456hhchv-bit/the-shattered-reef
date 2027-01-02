# joins the nineteen bright scenes (g_NAME.mp4) to the sound of the film that's there now. python3 gcut.py SCENES_DIR OLD.mp4 OUT.mp4
import subprocess as S,sys,os
E='water 356, deep 388, sink 416, lamp 300, bram 84, sefa 84, ode 84, tam 84, fleet 324, heart 456, take 228, hold 296, crack 296, eye 148, fall 508, wave 272, land 388, under 296, clive 244'
d,old,out=sys.argv[1:];E=[(a.split()[0],int(a.split()[1])) for a in E.split(', ')];F=[f'{d}/g_{n}.mp4' for n,_ in E];miss=[f for f in F if not os.path.exists(f)]
if miss:sys.exit('missing '+' '.join(miss))
i=[];fc=''
for k,((n,f),p) in enumerate(zip(E,F)):
    c=int(S.check_output(['ffprobe','-v','error','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',p]).decode().strip().strip(','));print(n,c,f,'' if c>=f else 'SHORT');i+=['-i',p];fc+=f'[{k}:v]trim=end_frame={f},setpts=N/60/TB,tpad=stop_mode=clone:stop={max(0,f-c)},format=yuv420p[v{k}];'
fc+=''.join(f'[v{k}]' for k in range(len(E)))+f'concat=n={len(E)}:v=1[v]';S.check_call(['ffmpeg','-loglevel','error','-y',*i,'-filter_complex',fc,'-map','[v]','-r','60','-c:v','libx264','-preset','medium','-crf','10','/tmp/gall.mp4'])
e=['ffmpeg','-loglevel','error','-y','-i','/tmp/gall.mp4','-i',old,'-map','0:v','-map','1:a','-c:v','libx264','-preset','slower','-b:v','2500k','-maxrate','6500k','-bufsize','9000k','-profile:v','high','-level','4.0','-g','120','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-passlogfile','/tmp/pg']
S.check_call(e+['-pass','1','-an','-f','null','/dev/null']);S.check_call(e+['-pass','2','-c:a','copy','-movflags','+faststart',out]);print(os.path.getsize(out)/1e6,'MB')
