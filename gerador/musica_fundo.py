import subprocess, pathlib, sys
T='/home/claude/work/trilhas/t1.mp3'
def com_musica(src,dst,off,vol=0.55):
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-ss',str(off),'-t','9','-i',T,'-filter_complex',
      f'[1:a]volume={vol},afade=t=in:st=0:d=0.6,afade=t=out:st=8.3:d=0.7,aresample=48000[m];[0:a]aresample=48000[a];[a][m]amix=inputs=2:normalize=0:duration=first[o]',
      '-map','0:v','-map','[o]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',dst],check=True)
for pasta,pref in [('dedikar/2026-12-03-quem-trabalha-para-quem','Trabalha'),('dedikar/2026-12-08-programa-fundadores','Fundadores'),('dedikar/2026-12-09-reativa-climatizacao','ReativaClima')]:
    src=pathlib.Path('out/final')/pasta; dst=pathlib.Path('out/musica')/pasta; dst.mkdir(parents=True,exist_ok=True)
    for i in range(1,7):
        com_musica(str(src/f'{pref}_slide_{i}.mp4'),str(dst/f'{pref}_slide_{i}.mp4'),((i-1)*9)%11)
    print('ok',pref)
