"""Before-and-after drawings: a thing you buy on the left, the AWS service on the right."""
M, D, L, B, S = '#c9cedb', '#8a90a1', '#eef0f6', '#101114', '#5cc8ff'   # metal, shade, light, black, sky
def r(x, y, w, h, f, rx=4, x2=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}"{x2}/>'
def c(x, y, q, f, x2=''): return f'<circle cx="{x}" cy="{y}" r="{q}" fill="{f}"{x2}/>'
def p(d, f='none', s=B, w=4): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def shadow(x, w): return f'<ellipse cx="{x}" cy="152" rx="{w}" ry="6" fill="#000" fill-opacity=".35"/>'
CLOUD = '<path d="M214 140a36 36 0 0 1-3-72 53 53 0 0 1 101-10 41 41 0 0 1 4 82z" fill="#2f6bff" stroke="#5cc8ff" stroke-width="6" stroke-linejoin="round"/>'
ARROW = p('M146 92h18M156 83l9 9-9 9', s='#fff', w=5)

def tower(x, y=38, w=56, h=112):
    return r(x,y,w,h,M,6)+r(x+w-12,y,12,h,D,6)+r(x+8,y+10,w-26,12,L,3)+r(x+8,y+28,w-26,12,L,3)+''.join(r(x+8,y+54+i*9,w-26,4,D,2) for i in range(4 if h>100 else 2))+c(x+13,y+h-12,4,S)
def screen(x, y, w, h, f): return r(x,y,w,h,B,7)+r(x+6,y+6,w-12,h-12,f,3)
def can(x, y, w, h, f, e):
    k = w/2
    return f'<path d="M{x} {y}v{h}a{k} 9 0 0 0 {w} 0v-{h}" fill="{f}"/><ellipse cx="{x+k}" cy="{y}" rx="{k}" ry="9" fill="{e}"/>'+''.join(p(f'M{x} {y+h*i/3:.0f}a{k} 9 0 0 0 {w} 0', s='#2f6bff', w=3) for i in (1,2))

LEFT = {
 'server': shadow(80,46)+tower(50),
 'desktop': shadow(80,66)+tower(108,64,34,86)+screen(18,44,84,64,'#7f8798')+r(54,108,12,18,D,0)+r(38,124,44,7,M,3)+r(18,138,80,11,L,3),
 'drives': shadow(80,58)+r(26,94,108,54,D,8)+r(26,90,108,54,M,8)+c(118,130,4,S)+r(34,38,92,58,D,8)+r(34,34,92,58,L,8)+c(72,63,23,M)+c(72,63,7,D)+p('M112 80L88 62',s=B,w=5)+c(112,80,6,B),
 'database': shadow(80,58)+r(26,36,108,114,'#5b6070',7)+''.join(r(33,43+i*35,94,29,M,3)+c(43,57.5+i*35,4,S)+''.join(r(56+j*17,51+i*35,12,13,D,2) for j in range(4)) for i in range(3)),
 'tapes': shadow(80,60)+r(34,112,100,36,D,6)+r(26,46,108,70,'#5b6070',8)+r(26,42,108,70,M,8)+r(38,52,84,16,L,3)+r(44,76,72,24,B,12)+c(58,88,8,L)+c(102,88,8,L)+c(58,88,3,B)+c(102,88,3,B),
 'extra': shadow(80,66)+tower(18,52,38,98)+f'<g opacity=".45">{tower(62,52,38,98)}{tower(106,52,38,98)}</g>',
}
RIGHT = {
 'server': r(238,54,52,72,'#fff',6)+''.join(r(246,63+i*19,36,11,'#cfe0ff',3)+c(252,68.5+i*19,2.5,'#2f6bff') for i in range(3)),
 'desktop': screen(226,58,78,54,'#fff')+r(259,112,12,9,B,0)+r(246,120,38,6,B,3)+p('M258 72v22l6-6 5 10 5-3-5-9h8z',f='#2f6bff',s='#2f6bff',w=1),
 'drives': p('M238 72l8 52h38l8-52',f='#fff',s='#fff',w=4)+'<ellipse cx="265" cy="72" rx="29" ry="9" fill="#cfe0ff"/>'+r(252,90,26,20,'#2f6bff',3)+p('M257 97h16M257 103h10',s='#fff',w=2.5),
 'database': can(240,64,50,52,'#fff','#cfe0ff'),
 'tapes': p('M265 52l28 10v22c0 20-12 32-28 40-16-8-28-20-28-40V62z',f='#fff',s='#fff',w=3)+p('M253 88l9 9 16-19',s='#2f6bff',w=6),
 'extra': r(222,88,24,38,'#fff',4)+r(253,72,24,54,'#fff',4)+r(284,88,24,38,'#ffffff55',4,' stroke="#fff" stroke-width="2.5" stroke-dasharray="5 4"')+p('M296 101v12M290 107h12',s='#fff',w=3)+''.join(r(x,y,14,4,'#2f6bff',2) for x,y in ((227,96),(227,104),(258,80),(258,88),(258,96))),
}
def pic(name, label): return f'<svg viewBox="4 20 364 142" role="img" aria-label="{label}">{LEFT[name]}{ARROW}{CLOUD}{RIGHT[name]}</svg>'
