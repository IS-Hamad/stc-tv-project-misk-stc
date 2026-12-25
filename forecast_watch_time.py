import pandas as pd, numpy as np, json
from sklearn.linear_model import Ridge
df=pd.read_excel('data/stc_TV_Data_Set_T2.xlsx')[['date_','Total_watch_time_in_houres']]
df.columns=['ds','y']; df.ds=pd.to_datetime(df.ds); df=df.sort_values('ds').reset_index(drop=True)
def feats(dates,start):
    t=(dates-start).dt.days.values.astype(float)
    dow=dates.dt.dayofweek.values
    return np.column_stack([t]+[(dow==k).astype(float) for k in range(7)])
start=df.ds.min(); X=feats(df.ds,start); y=df.y.values
# backtest last 14 observed days
model=Ridge(alpha=10).fit(X[:-14],y[:-14]); pred=model.predict(X[-14:])
mape=float(np.mean(np.abs((y[-14:]-pred)/y[-14:]))*100)
naive=float(np.mean(np.abs((y[-14:]-y[-21:-14].mean())/y[-14:]))*100)
# final model + 60 calendar days, weekdays only pattern preserved
model.fit(X,y)
future=pd.date_range(df.ds.max()+pd.Timedelta(days=1),periods=60)
fc=pd.DataFrame({'ds':future,'yhat':model.predict(feats(pd.Series(future),start)).round(1)})
fc.to_csv('forecast_60d.csv',index=False)
res=dict(observed_days=len(df),start=str(df.ds.min().date()),end=str(df.ds.max().date()),note='Weekend days absent from source (86 of 120 calendar days)',mean_hours=round(float(df.y.mean()),1),monthly_mean={str(k):round(float(v),1) for k,v in df.groupby(df.ds.dt.month).y.mean().items()},backtest14_mape_pct=round(mape,2),naive_mape_pct=round(naive,2),forecast_next60_mean=round(float(fc.yhat.mean()),1),trend_hours_per_day=round(float(model.coef_[0]),2))
json.dump(res,open('forecast_metrics.json','w'),indent=2); print(json.dumps(res,indent=2))
