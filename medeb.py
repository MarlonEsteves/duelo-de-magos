import subprocess,numpy as np
for k in 'toque firme compra engasta abrir forja dado'.split():
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'/home/user/duelo/som/{k}.mp3','-ac','1','-ar','44100','-f','f32le','-'],capture_output=True).stdout,'<f4');S=np.abs(np.fft.rfft(a))**2;f=np.fft.rfftfreq(len(a),1/44100);n=np.abs(a)>.05
    print(k,f'{len(a)/44100:.2f}s rms {np.sqrt((a[n]**2).mean()):.2f} acima de 400Hz {S[f>400].sum()/S.sum():.0%} início {np.argmax(n)/44.1:.0f}ms')
