import geopandas as gpd, rasterio, numpy as np, json
from rasterio.mask import mask
B='/mnt/user-data/uploads/Artigo/'
t=gpd.read_file(B+'Atlas_WebGIS/territorios.geojson').to_crs(31982); t['g']=t.geometry.buffer(0)
r24=rasterio.open('cob2024_utm.tif'); r04=rasterio.open('cob2004_utm.tif')
def px(r,g,cls=35):
    a,_=mask(r,[g],crop=True,nodata=0); return (a[0]==cls).sum()*0.09
out={}
for _,row in t.iterrows():
    g=row.g
    bands=[g, g.buffer(1000).difference(g), g.buffer(3000).difference(g.buffer(1000)), g.buffer(5000).difference(g.buffer(3000))]
    v24=[px(r24,b) for b in bands]; v04=[px(r04,b) for b in bands]
    out[row.nome]=dict(num=int(row.num),dentro24=v24[0],f01=v24[1],f13=v24[2],f35=v24[3],anel24=sum(v24[1:]),dentro04=v04[0],anel04=sum(v04[1:]),area_ring=(g.buffer(5000).difference(g)).area/1e4)
for k,v in sorted(out.items(),key=lambda x:x[1]['num']):
    print(f"{v['num']} {k:25s} dentro {v['dentro24']:5.1f} | 0-1 {v['f01']:6.1f} 1-3 {v['f13']:6.1f} 3-5 {v['f35']:6.1f} | anel {v['anel24']:7.1f} | 2004 anel {v['anel04']:6.1f} dentro {v['dentro04']:4.1f}")
json.dump(out,open('numeros.json','w'),ensure_ascii=False,indent=1)
tres=['Ilhas de Abaetetuba','Ramal do Piratuba','Programa Raízes']
s=sum(out[k]['anel24'] for k in tres); d=sum(out[k]['dentro24'] for k in tres)
print('3 mais afetados: anel',round(s,1),'dentro',round(d,1),'razao',round(s/d,0))
print('8: soma aneis',round(sum(v['anel24'] for v in out.values()),1),'soma dentro',round(sum(v['dentro24'] for v in out.values()),1))
u=t.g.unary_union; print('uniao anel 8', round(px(r24,u.buffer(5000).difference(u)),1))
