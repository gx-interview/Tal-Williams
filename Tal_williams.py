import os
import pandas as pd


df=pd.read_csv('source.csv')

time_diff=6
df['Datetime']=pd.to_datetime(df['Datetime']) #converting df string to objetct
df['Datetime']=df['Datetime']+pd.Timedelta(hours=time_diff)

df_pivot = df.pivot(index='Datetime', columns='Name', values='Price').reset_index() #pivot to manipulate table
df_pivot['price_diff'] = df_pivot['ProductB'] - df_pivot['ProductA']
df = df.merge(df_pivot[['Datetime','price_diff']], on='Datetime', how='left') #merge matches based on times and diff


df.loc[(df['Name'] == 'ProductA') & (df['Purity'] == 'Pure'), 'Total'] = df['Amount'] * df['Price']

df.loc[df['Name'] == 'ProductB', 'Total'] = df['price_diff'] * df['Amount']  #conditions applied directlu

df.loc[df['Purity'] == 'Impure', 'Total'] = 0.75 * df['Price'] * df['Amount']

print(df)
df.to_csv('Results.csv',index=False)


