import math
L=[]
for side in (-1,1):
    for i in range(9):
        a=math.radians(200-i*17) if side<0 else math.radians(-20+i*17)
        # leaves along lower arc from bottom to top on each side
        t=math.radians(110+i*16)
        x=60+side*math.cos(t-math.pi/2)*0; 
for side in (-1,1):
    for i in range(9):
        ang=math.radians(100+i*15)  # 100..235 deg measured from top clockwise? use polar from center
        th=math.radians(90+ (i*14+10))  # angle from +x axis, going around bottom
        cx=60+side*44*math.cos(math.radians(-48+i*13)); cy=60-44*math.sin(math.radians(-48+i*13))
        rot=(-(-48+i*13))*side+ (90 if side>0 else -90)
        L.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="7.5" ry="3.2" transform="rotate({rot:.0f} {cx:.1f} {cy:.1f})"/>')
leaves=''.join(L)
svg=f'''<svg class="emb" viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="57" fill="#001E62" stroke="#F1C400" stroke-width="2"/><circle cx="60" cy="60" r="51" fill="none" stroke="#F1C400" stroke-width=".8" opacity=".55"/><g fill="#F1C400">{leaves}</g><path d="M60 27l23 7v24c0 17-11 28-23 33-12-5-23-16-23-33V34z" fill="#0a2a7a" stroke="#F1C400" stroke-width="2"/><path d="M60 27l23 7v8H37v-8z" fill="#C63527"/><path d="M44 54c6-2 11-1 16 3 5-4 10-5 16-3v20c-6-2-11-1-16 3-5-4-10-5-16-3z" fill="#fff8e1"/><path d="M60 57v20" stroke="#001E62" stroke-width="1.2"/><path d="M48 60c3-.6 6-.3 9 1M48 65c3-.6 6-.3 9 1M63 61c3-1.3 6-1.6 9-1M63 66c3-1.3 6-1.6 9-1" stroke="#9aa6c8" stroke-width="1" fill="none"/><path d="M60 30.5l1.6 3.4 3.7.4-2.8 2.5.8 3.6-3.3-1.9-3.3 1.9.8-3.6-2.8-2.5 3.7-.4z" fill="#F1C400"/><text x="60" y="104" text-anchor="middle" font-family="EB Garamond,serif" font-weight="700" font-size="10" letter-spacing="2" fill="#F1C400">MMXXVII</text></svg>'''
open('/home/user/keio/emblem.svg','w').write(svg)
open('/tmp/emb.html','w').write('<html><body style="background:#eee">'+svg.replace('class="emb"','width="360" height="360"')+'</body></html>')
