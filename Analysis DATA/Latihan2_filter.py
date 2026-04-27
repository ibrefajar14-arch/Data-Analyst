import pandas as pd
df = pd.read_csv('GoogleApps.csv')

#rating terendah secara spesifik
print(df['Rating'].min()) #1.0

#nilai tengah dari harga
print(df['Price'].median())

#Rata" dari ukuran aplikasi yang harganya diatas 100
print(df[df['Price'] > 100]['Size'].mean()) #8.902825520833336