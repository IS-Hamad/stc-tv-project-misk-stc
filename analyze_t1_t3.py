import pandas as pd, numpy as np, json
from collections import Counter
p1=pd.read_excel('/home/hatch/workspace/user/files/stc_TV_Data_Set_T1_0_4i76.xlsb',engine='pyxlsb')
p2=pd.read_excel('/home/hatch/workspace/user/files/stc_TV_Data_Set_T11_2_7y45.xlsx',header=None,names=p1.columns)
print('part1',p1.shape,'part2',p2.shape)
print('cols equal',list(p1.columns)==list(p2.columns))
df=pd.concat([p1,p2],ignore_index=True)
print('merged',df.shape,'dupes',df.duplicated().sum())
df=df.drop_duplicates()
print('dedup',df.shape)
print(df.dtypes.to_string())
print('users',df.user_id_maped.nunique(),'programs',df.program_name.nunique())
print('hd values',df.hd.value_counts(dropna=False).head(10).to_dict())
print('class',df.program_class.value_counts(dropna=False).to_dict())
# HD analysis
g=df.groupby(['program_class','hd']).agg(sessions=('user_id_maped','size'),users=('user_id_maped','nunique'),hours=('duration_seconds',lambda s:s.sum()/3600),avg_min=('duration_seconds',lambda s:s.mean()/60)).round(2)
print(g.to_string())
share=df.groupby('program_class').hd.mean()*100
print('HD share % by class',share.round(1).to_dict())
top=df.groupby('program_name').agg(sessions=('user_id_maped','size'),hours=('duration_seconds',lambda s:s.sum()/3600)).sort_values('hours',ascending=False).head(10)
print(top.round(1).to_string())
# recommender: item-item co-occurrence for Moana watchers
moana_users=df[df.program_name.astype(str).str.contains('Moana',case=False,na=False)].user_id_maped.unique()
print('moana users',len(moana_users))
sub=df[df.user_id_maped.isin(moana_users)]
rec=sub[~sub.program_name.astype(str).str.contains('Moana',case=False,na=False)].groupby('program_name').user_id_maped.nunique().sort_values(ascending=False).head(10)
print('moana recs',rec.to_dict())
df.to_csv('data/t1_merged.csv.gz',index=False,compression='gzip')
res=dict(rows=int(len(df)),users=int(df.user_id_maped.nunique()),programs=int(df.program_name.nunique()),hd_share_by_class={k:round(float(v),1) for k,v in share.items()},top_programs={k:round(float(v),1) for k,v in top.hours.items()},moana_users=int(len(moana_users)),moana_recommendations={k:int(v) for k,v in rec.items()})
json.dump(res,open('t1_t3_metrics.json','w'),indent=2,ensure_ascii=False); print(json.dumps(res,indent=2,ensure_ascii=False))
