"""One year, 24 solar terms and 120 beats. Time is in integer frames."""
from pathlib import Path
from math import radians
import json

FPS = 24
levels = ('立春 雨水 惊蛰 春分 清明 谷雨 立夏 小满 芒种 夏至 小暑 大暑 '
          '立秋 处暑 白露 秋分 寒露 霜降 立冬 小雪 大雪 冬至 小寒 大寒').split()
names = ('掌心 开田 檐雨 初雷 纸鸢 扫墓 浸种 出芽 水车 插秧 长昼 萤火 骤雨 '
         '扬花 垂穗 归担 开镰 晒谷 风谷 入仓 初雪 归舟 一盏 取米 开甑 团圆 一炷香 人间·二十四节气').split()
beats = [6] + [4]*24 + [6,6,6]
timeline = []
total = 0
for k,(scene,n) in enumerate(zip(names,beats,strict=True),1):
    timeline.append((k,total,n*18,scene))
    total += n*18
assert len(levels)==24 and total==2160

# Frames in which the next plate starts to show. Other edits are hard cuts.
fades = {1:.85, 2:.42, 4:.40, 6:.49, 7:.54, 8:.47, 10:.41, 11:.58,
         12:.35, 13:.52, 15:.42, 17:.33, 19:.44, 20:.65, 21:.45, 23:.4,
         25:.73, 26:.76, 27:.96}
wide=(.50,.50,1.022,0.)
paths={
 1: ((.48,.54,1.10,0),(.468,.592,1.53,-2)),
 2: ((.50,.57,1.35,0),wide),
 3: ((.515,.425,1.38,0),(.523,.63,1.43,0)),
 4: ((.50,.66,1.69,0),wide),
 5: (wide,(.49,.410,1.22,0)),
 6: ((.47,.48,1.11,0),(.56,.522,1.24,0)),
 7: ((.5,.5,1.05,-1),(.50,.50,1.49,6)),
 8: ((.50,.51,1.19,0),wide),
 9: ((.60,.54,1.36,-1),wide),
 10: (wide,(.50,.585,1.38,0)),
 11: ((.55,.55,1.20,0),wide),
 12: (wide,(.567,.475,1.23,0)),
 13: ((.50,.51,1.27,0),wide),
 14: ((.456,.48,1.18,0),(.556,.48,1.26,0)),
 15: ((.482,.55,1.13,0),(.58,.435,1.29,0)),
 16: ((.544,.60,1.44,0),wide),
 17: (wide,(.485,.56,1.26,0)),
 18: ((.50,.50,1.27,-4),wide),
 19: ((.448,.554,1.19,0),(.561,.446,1.19,0)),
 20: (wide,(.50,.50,1.29,0)),
 21: ((.5,.5,1.26,0),wide),
 22: (wide,(.53,.54,1.31,0)),
 23: ((.48,.52,1.12,0),(.56,.49,1.26,0)),
 24: ((.50,.48,1.22,0),(.48,.58,1.32,0)),
 25: (wide,(.50,.554,1.38,0)),
 26: ((.50,.50,1.14,0),wide),
 27: ((.5,.56,1.16,0),(.50,.469,1.30,0)),
 28: ((.50,.50,1.09,0),wide)
}
def pose(k,x):
    a,b = paths[k]
    # Monotone cubic with a small running start and a longer brake on wide reveals.
    t=x+.44*x*(1-x)*(2*x-1)
    if b==wide: t=1-(1-x)**1.58
    if k in (1,7,10,17,25,27): t=.52*x+.48*x*x
    px,py,_,r = [v+(w-v)*t for v,w in zip(a,b)]
    return px,py,a[2]*(b[2]/a[2])**t,radians(r)

if __name__=='__main__':
    rows=[dict(scene=n,gate=levels[k-2] if 2<=k<=25 else '',start=f/FPS) for k,f,d,n in timeline]
    Path(__file__).with_name('cut.js').write_text('const cut = '+json.dumps(rows,ensure_ascii=False,indent=1)+';\nconst runtime = '+str(total/FPS)+';\n',encoding='utf8')
