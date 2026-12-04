import sys,math,os,subprocess
sys.path.insert(0,'/workspace/anim-kits/stickman-video-director/skills/directing-stickman-videos/scripts')
sys.path.insert(0,'/workspace/anim-kits/stickman-styles-work/common')
from PIL import Image,ImageDraw
import b7_pixel_primitives as P
import mix
W,H,FPS,DUR=320,180,24,4.0
os.makedirs('frames',exist_ok=True)
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
for f in range(int(FPS*DUR)):
    t=f/FPS
    im=Image.new('RGB',(W,H),'#29223e'); d=ImageDraw.Draw(im)
    for y in range(0,H,4): d.line((0,y,W,y),fill='#2b2442' if (y//4)%2 else '#29223e')
    d.rectangle((0,136,W,H),fill='#1c1630'); d.line((0,136,W,136),fill='#4a3f73')
    # pedestal + button
    d.rectangle((232,112,254,136),fill='#3b3260'); pressed=t>2.0
    d.rectangle((236,108+(2 if pressed else 0),250,112),fill='#e0524f' if not pressed else '#ff9a8f')
    # walk in then reach
    walk=ease(t/1.4); hx=40+walk*130
    mode='idle'; look=1; hand={}
    if t>1.4:
        mode='reach'; r=ease((t-1.4)/0.5)
        hand={'right':(13.7*r+(-2)*(1-r), 3*r+14.4*(1-r)) if True else None}
        if t>2.0: hand={'right':(13.7-1.2*ease((t-2.0)/.1)+1.2*ease((t-2.15)/.2),3+1.2*ease((t-2.0)/.1)-1.2*ease((t-2.15)/.2))}
    bob=math.sin(t*10)*0.8 if t<1.4 else 0
    feet=None
    if t<1.4:
        ph=t*7; feet={'left':(hx-2+5*math.sin(ph),136-1-max(0,math.cos(ph))*3),'right':(hx+2-5*math.sin(ph),136-1-max(0,-math.cos(ph))*3)}
        # keep within IK range
    else: feet={'left':(hx-3,135),'right':(hx+4,135)}
    try:
        pose=P.make_pose((hx,118+bob),mode if mode!='idle' else 'idle',look,lean=0.08 if t>1.4 else 0,feet=feet,hand_offsets=hand or None)
    except ValueError as e:
        feet=None; pose=P.make_pose((hx,118),mode,look,hand_offsets=hand or None)
    P.draw_actor(im,pose,look,'happy' if t>2.0 else ('shock' if 1.4<t<2.0 else 'neutral'),blink=(int(t*3)%7==0 and t%0.33<.08))
    # glow ring when pressed
    if pressed:
        r=int(6+ (t-2.0)*40)
        if r<60: d.ellipse((243-r,108-r//2,243+r,108+r//2),outline='#ff9a8f')
    if t>0.3: P.draw_caption(im,"I'M HERE. PRESS THE BUTTON.",y=160,scale=1)
    P.upscale(im,4).save(f'frames/{f:04d}.png')
mix.mix('/workspace/anim-kits/stickman-styles-work/voice/out/b7.wav',DUR,[(0.4,'swish'),(2.0,'click'),(2.05,'chime')],'b7.wav')
subprocess.run(['ffmpeg','-y','-v','error','-framerate',str(FPS),'-i','frames/%04d.png','-i','b7.wav','-c:v','libx264','-pix_fmt','yuv420p','-c:a','aac','-shortest','/workspace/anim-kits/renders/stickman-styles/B7.mp4'],check=True)
print('done')
