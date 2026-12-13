import geopandas as gpd, rasterio, numpy as np, json
from rasterio.mask import mask
from rasterio.warp import reproject, Resampling, calculate_default_transform
from rasterio.io import MemoryFile
from PIL import Image
U='/mnt/user-data/uploads/Artigo/Mapas/uso e ocupação de solo/cobertura_%d_recorte_aneis.tif'
S='/tmp/claude-0/-home-claude/7bf4247e-3aa8-5de6-aa34-277062c44e4d/scratchpad/'
t=gpd.read_file(S+'aneis/territorios_iterpa.gpkg').to_crs(31982); t['g']=t.geometry.buffer(0)
cls={'dende':[35],'pasto':[15],'mina':[30],'floresta':[3,6]}
cor={'dende':(214,92,30),'pasto':(233,196,60),'mina':(140,60,160)}
out={r.nome:{'num':int(r.num)} for _,r in t.iterrows()}
mun={}
for ano in (2004,2014,2024):
    src=rasterio.open(U%ano)
    # PNG overlays in 4326
    a=src.read(1)
    for k,c in cor.items():
        m=np.isin(a,cls[k]); img=np.zeros(a.shape+(4,),np.uint8); img[m]=c+(235,)
        Image.fromarray(img).save(f'camadas/{k}_{ano}.png',optimize=True)
    tr,w,h=calculate_default_transform(src.crs,31982,src.width,src.height,*src.bounds,resolution=30)
    d=np.zeros((h,w),np.uint8)
    reproject(a,d,src_transform=src.transform,src_crs=src.crs,dst_transform=tr,dst_crs=31982,resampling=Resampling.nearest)
    with MemoryFile() as mf:
        with mf.open(driver='GTiff',height=h,width=w,count=1,dtype='uint8',crs=31982,transform=tr) as r:
            r.write(d,1)
            for _,row in t.iterrows():
                g=row.g; ring=g.buffer(5000).difference(g)
                for nm,geo in (('in',g),('anel',ring)):
                    x,_=mask(r,[geo],crop=True,nodata=0); x=x[0]
                    for k,cc in cls.items():
                        out[row.nome][f'{k}_{nm}_{ano}']=round(float(np.isin(x,cc).sum()*0.09),1)
                out[row.nome]['area_anel']=round(ring.area/1e4,1); out[row.nome]['area_in']=round(g.area/1e4,1)
    print(ano,'ok')
print(json.dumps(src.bounds))
json.dump(out,open('stats.json','w'),ensure_ascii=False,indent=1)
for k,v in out.items(): print(k,{x:v[x] for x in v if '2024' in x or '2004' in x})
