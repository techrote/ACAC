# Input j: width, height, host_mask, opening, floor, seam_side. b: native authored 8-bit plane bytes normalized by native painter. No host composite.
M={28,62,64,66}
def measure(j,b):
 w,h=j['width'],j['height']; ax,ay,bx,by=j['host_mask'].get('allow_rect',[4,4,w-5,h-5])
 coords=lambda box:[y*w+x for y in range(box[1],box[3]+1) for x in range(box[0],box[2]+1)]
 op,fl=coords(j['opening']),coords(j['floor']); x0,y0,x1,y1=j['floor'];inner=x1+1 if j['seam_side']=='left' else x0-1; direction=1 if j['seam_side']=='left' else -1
 clear=sum(b[i]==0 for i in op);metal=sum(b[i] in M for i in fl);join=sum(b[y*w+inner] in M for y in range(y0,y1+1));outside=sum(bool(m) for i,m in enumerate(b) if not(ax<=i%w<=bx and ay<=i//w<=by))
 depth=0
 for k in range(1,10):
  c=inner+direction*(k-1)
  if not ax<=c<=bx or not any(b[y*w+c] in M for y in range(y0,y1+1)):break
  depth=k
 seen={i for i in fl if b[i] in M and ax<=i%w<=bx and ay<=i//w<=by}; queue=list(seen)
 for i in queue:
  x,y=i%w,i//w
  for nx,ny in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
   k=ny*w+nx
   if ax<=nx<=bx and ay<=ny<=by and k not in seen and b[k] in M:seen.add(k);queue.append(k)
 inland=sum(direction*(i%w-inner)>=4 for i in seen)
 reach=max([direction*(i%w-inner)+1 for i in seen] or [0])
 exact=clear==70 and metal==30 and join>0 and outside==0
 return dict(opening=clear,floor=metal,join=join,outside=outside,consecutive=depth,component=len(seen),inland=inland,reach=reach,exact=exact,connected=exact and inland>0,substantial=exact and inland>=12)
