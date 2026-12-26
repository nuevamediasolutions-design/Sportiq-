from lib import *
R='<span style="color:ACC">'
P='M62 18L20 42L6 88L38 98L44 80V188H156V80L162 98L194 88L180 42L138 18C128 34 72 34 62 18Z'
def js(t,col,ink,txt,w=380,fs=80,stripes=False):
    st=''.join(f'<rect x="{x}" y="0" width="16" height="200" fill="#111"/>' for x in (52,84,116,148)) if stripes else ''
    return f'<div class="a" data-t="{t}" style="text-align:center;flex:1"><svg width="{w}" height="{w}" viewBox="0 0 200 200"><defs><clipPath id="c{txt}"><path d="{P}"/></clipPath></defs><path d="{P}" fill="{col}"/><g clip-path="url(#c{txt})">{st}</g><path d="M62 18C72 34 128 34 138 18L130 14C120 26 80 26 70 14Z" fill="{ink}"/><rect x="58" y="96" width="84" height="70" rx="10" fill="{"#fff" if stripes else "none"}" opacity=".92"/><text x="100" y="152" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{fs}" fill="{"#111" if stripes else ink}">{txt}</text></svg></div>'
