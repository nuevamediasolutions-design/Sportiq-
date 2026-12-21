import sys,subprocess,numpy as np,cv2
W,Y0,Y1=1080,1320,1470;Hh=Y1-Y0;N=int(91.7*30)
src=subprocess.Popen(['ffmpeg','-v','error','-i','/home/claude/ep3/orig.mp4','-vf',f'crop={W}:{Hh}:0:{Y0},fps=30','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
dst=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{Hh}','-r','30','-i','-','-c:v','qtrle','/home/claude/ep3/cap.mov'],stdin=subprocess.PIPE)
k=np.ones((3,3),np.uint8)
while True:
    b=src.stdout.read(W*Hh*3)
    if len(b)<W*Hh*3:break
    f=np.frombuffer(b,np.uint8).reshape(Hh,W,3)
    B,G,R=[f[...,i].astype(np.int16) for i in range(3)]
    mn=np.minimum(np.minimum(R,G),B)
    white=np.clip((mn-170)*4,0,255).astype(np.uint8)
    yel=((R>200)&(G>165)&(B<120)).astype(np.uint8)*255
    # fill the yellow box including the dark letters inside it
    n,lab,st,_=cv2.connectedComponentsWithStats(yel)
    box=np.zeros_like(yel)
    for i in range(1,n):
        x,y,w,h,a=st[i]
        if a>800 and h>40: box[y:y+h,x:x+w]=255
    a=np.maximum(white,box)
    a=cv2.GaussianBlur(a,(3,3),0)
    dst.stdin.write(np.dstack([f,a]).tobytes())
dst.stdin.close();dst.wait()
