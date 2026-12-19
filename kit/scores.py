"""Daily football results reel. Helpers for a scene of results:
   league(T, i, 'പ്രീമിയർ ലീഗ്', [(word, 'ഹോം', 2, 1, 'എവേ'), ...], page='1/2')   at most 5 matches a scene; word = index of the first
   spoken word of that match, so each row appears as it is read. The winner is shown in the accent colour, a draw in white.
   big(T, i, 'വലിയ ഫലം', 'ഹോം', 4, 0, 'എവേ')   one headline match, full size."""
from lib import *
def _row(t,h_,a,b,w):
    hi=lambda x,y:'color:ACC' if x>y else 'color:#fff'
    f=lambda s:46 if len(s)<9 else 40 if len(s)<12 else 35
    return f'<div class="a" data-t="{t}" style="display:flex;align-items:center;height:134px;margin-top:16px;background:rgba(255,255,255,.1);border-left:10px solid ACC;font-weight:800;line-height:1.15"><div style="flex:1;min-width:0;text-align:right;font-size:{f(h_)}px;padding:12px 18px 0 10px;{hi(a,b)}">{h_}</div><div style="width:190px;text-align:center;font-size:84px;background:#fff;color:#0b1430;height:134px;line-height:146px;letter-spacing:-2px">{a}–{b}</div><div style="flex:1;min-width:0;font-size:{f(w)}px;padding:12px 10px 0 18px;{hi(b,a)}">{w}</div></div>'
def league(T,i,name,ms,page=''):
    assert len(ms)<=5
    return h(T(i),name+(f' <span style="font-size:48px;color:#fff">{page}</span>' if page else ''),96,'ACC')+''.join(_row(T(w),a,x,y,b) for w,a,x,y,b in ms)
def big(T,i,label,a,x,y,b): return k(T(i),label)+vs(T(i),x,a,y,b,None,0 if x>y else 1 if y>x else None)
