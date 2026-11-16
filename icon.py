import zlib,struct,math,os
COL=[(225,50,58),(255,184,28),(19,163,90),(31,99,240)]
def png(n,path,round_bg):
    bg=(10,18,48);rows=[]
    c=(n-1)/2;R=n*0.40
    for y in range(n):
        row=bytearray([0])
        for x in range(n):
            dx,dy=x-c,y-c;d=math.hypot(dx,dy)
            a=(math.atan2(dy,dx)+math.pi/2)%(2*math.pi)
            if round_bg and d>n/2-0.5: px=(0,0,0,0)
            elif d<n*0.055: px=(238,242,255,255)
            elif d<R:
                seg=int(a/(2*math.pi)*8)
                edge=abs((a/(2*math.pi)*8)-round(a/(2*math.pi)*8))*2*math.pi/8*d
                px=(bg+(255,)) if edge<n*0.006 else COL[seg%4]+(255,)
            else: px=bg+(255,)
            row+=bytes(px)
        rows.append(bytes(row))
    raw=b''.join(rows)
    def ch(t,d):return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
    os.makedirs(os.path.dirname(path),exist_ok=True)
    open(path,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',n,n,8,6,0,0,0))+ch(b'IDAT',zlib.compress(raw,9))+ch(b'IEND',b''))
for name,n in [('mdpi',48),('hdpi',72),('xhdpi',96),('xxhdpi',144),('xxxhdpi',192)]:
    png(n,f'app/res/mipmap-{name}/ic_launcher.png',True)
png(512,'./icon-512.png',True)
print('icons ok')
