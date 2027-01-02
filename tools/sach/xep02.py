"""Tranh bài học tập 2, bai.py gọi. Cảnh truyện dùng lại lấy toạ độ sẵn ở quay02.py; hình nào chưa vẽ thì bỏ qua, chạy lại bai.py là có."""
import os
from quay02 import C
S=os.path.dirname(os.path.abspath(__file__));LA=[.06,.08,.14,.14,4,3,.5,4];LA2=[.94,.08,.14,.14,4,3,.45,4]
def xep(them,xuat,T,TU,CANH):
    def tu(n,lap=None,**k): them('2-tu-'+n,'b2-tu_'+n,the={'lap':f'b2-tu_{n}p'} if lap else {},lap=lap,**k)
    def canh(n,noi=0,hinh=None,**k):            # cảnh truyện: hình gốc lấy thẳng từ truyen/ep02*/hinh
        h=hinh or f'ep02/hinh/{n}'
        if not os.path.exists(f'{S}/../../truyen/{h}.webp'): return print('chưa có cảnh',n)
        c=C.get(n,{});d=dict(goc=f'truyen/{h}.webp')
        if c.get('gio'): d['gio']=[list(x) for x in c['gio'][:6]]
        if c.get('dau'): d['dau']=[c['dau']]
        if noi and c.get('mieng') and xuat(f'2-c{n}-v',f'v2-{n}',1152): d.update(v=f'2-c{n}-v',mieng=[c['mieng']],mat=c['mat'][:4],ho=c.get('ho',0))
        T['2-c'+n]={**d,**k}
    # thẻ từ vẽ riêng
    tu('ga',[2.2,1.1],gio=[[.62,.42,.14,.22,6,5,.8,5],[.5,.2,.08,.08,3,3,1,5],LA],cat=[.5,.45]);tu('thuyen',[1.3,1.3],gio=[[.5,.85,.5,.14,6,3,.5,6],[.5,.55,.16,.16,3,5,.45,0]],cat=[.5,.55])
    tu('mua',gio=[[.5,.9,.4,.1,5,5,1.6,7],[.2,.5,.16,.4,1,9,1.8,3],[.8,.5,.16,.4,1,9,1.7,3]],cat=[.5,.45]);tu('congchua',gio=[[.55,.1,.12,.12,5,4,.6,4],[.4,.45,.08,.3,4,3,.5,4],LA,LA2],cat=[.5,.4])
    tu('tuong',gio=[[.1,.15,.14,.14,5,3,.5,4],[.5,.25,.2,.14,2,3,.45,0]],cat=[.5,.5]);tu('sam',[.55,1.6],gio=[[.5,.2,.5,.2,8,4,.3,4]],cat=[.5,.4])
    # cảnh truyện dùng lại, cat = giữa chỗ cần thấy khi khung vuông
    for n,cat in {'03':[.5,.35],'04':[.35,.35],'11':[.78,.4],'20':[.45,.45],'22':[.5,.4],'29':[.55,.4],'36':[.8,.4],'39':[.68,.5],'49':[.6,.4],'63':[.35,.5],'61':[.3,.4]}.items(): canh(n,cat=cat)
    for n,cat in {'01':[.45,.4],'09':[.3,.4],'10':[.8,.35],'18':[.42,.4],'31':[.5,.4],'35':[.35,.35],'40':[.3,.35],'48':[.5,.4],'60':[.45,.4]}.items(): canh(n,1,cat=cat)
    canh('b33',1,'ep02b/hinh/33',cat=[.4,.4])
    for k in ('2-c01','2-c09','2-c18','2-c48','2-c31','2-c60'):
        if k in T: T[k].setdefault('than',[.5,.5,.3,.4])
    them('2-gq','b2-gq',900,'b2-gqv',{'chao':'b2-gqp','mung':'b2-gqp'},mieng=[[.515,.56,.15,.05]],mat=[[.355,.51,.1,.06],[.625,.475,.085,.06]],dau=[[.48,.5,.28,.14]],gio=[[.1,.5,.16,.2,5,4,.6,4],[.9,.5,.16,.2,-5,4,.55,4]],than=[.5,.55,.35,.35],cat=[.5,.45])
    them('2-gt','b2-gt',900,'b2-gtv',{'chao':'b2-gtp','mung':'b2-gtp'},mieng=[[.515,.475,.09,.035]],mat=[[.435,.385,.075,.04],[.59,.382,.065,.04]],dau=[[.5,.4,.26,.2]],gio=[[.5,.16,.26,.12,6,5,.7,4],[.2,.7,.14,.2,4,3,.5,4]],than=[.5,.5,.35,.35],cat=[.5,.42])
    if 'g_quan' in T: T['g_quan_run']=dict(goc='quan-run',than=[.5,.5,.24,.5],cat=[.5,.5])
    tm=dict(rain='2-tu-mua',minuong='2-tu-congchua',mountain='2-c40',wave='2-c35',elephant='2-c20',rooster='2-tu-ga',boat='2-tu-thuyen',wall='2-tu-tuong',storm='2-c03',dawn='2-c20',flood='2-c36',thunder='2-tu-sam',dike='2-c63',king='2-c22',queenie='2-c04',quan='g_quan_run',sontinh='2-c40',thuytinh='2-c35')
    thieu=[v for v in tm.values() if v not in T]
    can=dict(grammar=dict(a=[['2-c22'],['g_quan_run'],['2-c29'],['2-c04']],b=[['2-c60'],['2-c39'],['2-c31'],['2-c40']]),
     speak=dict(a={1:['2-c01'],9:['2-c09'],18:['2-c18'],48:['2-c48']},b={5:['2-c18'],7:['2-c10'],28:['2-c48'],33:['2-cb33']}),goi={'quy':['2-gq',.63],'thuytinh':['2-gt',.58]})
    thieu+=[k for l in can['grammar'].values() for x in l for k in x if k not in T]+[k for l in can['speak'].values() for x in l.values() for k in x if k not in T]+[x[0] for x in can['goi'].values() if x[0] not in T]
    if thieu:
        for k in [k for k in T if k.startswith('2-') or k=='g_quan_run']: del T[k]
        return print('tập 2 chưa đủ tranh bài học, app vẫn dùng hình 3D:',sorted(set(thieu)))
    TU['ep02']=tm;CANH['ep02']=can
