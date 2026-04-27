import pandas as pd
df = pd.read_csv('GoogleApps.csv')
#Aplikasi Pertama dari data 
print(df.head()) # Photo Editor & Candy Camera & Grid & ScrapBook

#Kategori Terakhir dari Data
print(df.tail()) # LIFESTYLE

#Harga tertinggi dari aplikasi yang ada di data
print(df.describe()) #400.000000

#Total jumlah kolom
df.info() #12