import glob,os,sys,subprocess
q,f,n,nq,na,sai=sys.argv[1:4]+[int(sys.argv[4]),int(sys.argv[5]),sys.argv[6]]
Q=sorted(glob.glob(f't46/{q}/*.png'))[:nq];F=sorted(glob.glob(f't46/{f}/*.png'))[:na];d='v_'+n;os.makedirs(d,exist_ok=True);[os.remove(x) for x in glob.glob(d+'/*')]
L=Q+F+[x for x in F[:na-12] for _ in(0,1,2)]
for i,x in enumerate(L):os.symlink(os.path.abspath(x),f'{d}/{i:04d}.png')
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',d+'/%04d.png','-vf','scale=1080:-2:flags=lanczos','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',sai],check=True);print(len(Q),len(F),len(L)/30)
