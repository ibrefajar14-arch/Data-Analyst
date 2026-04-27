import pandas as pd
df = pd.read_csv('GoogleApps.csv')

#1. How many apps are there in there in the 'BUSINESS 'Category'?
#1. Ada berapa aplikasi di dalam kategori 'BISNIS'?
print(df['Category'].value_counts())

#2. What is the ratio of apps for teenagers ('Teen') to those for children over 10 years old ('Everyone' 10+')?
#Round the answer to the nearest hundredth.
#2. Berapakah rasio aplikasi untuk remaja ('Teen') terhadap aplikasi untuk anak-anak di atas 10 tahun ('Everyone 10+')?
#Bulatkan jawaban ke dua desimal terdekat.
temp = df['Content Rating'].value_counts()
print('Ratio:', round(temp['Teen'] / temp['Everyone 10+'], 2))

#3.1 What is the average 'Rating' of 'Paid' apps?
#Round the answer to the nearest hundredth.
#3.1 Berapakah rata-rata 'Rating' aplikasi 'Berbayar'?
#Bulatkan jawaban ke dua desimal terdekat.
temp = df.groupby(by='Type')['Rating'].mean()
print(temp['Paid'])

#3.2 How much lower is the average'Rating of 'Free apps than the average  rating of 'Paid apps?
#Round the answer to the nearest hundredth.
#3.2 Seberapa rendah rata-rata peringkat aplikasi gratis dibandingkan dengan rata-rata peringkat aplikasi berbayar?
#Bulatkan jawaban ke dua desimal terdekat.
print(round(temp['Paid'] - temp['Free'], 2))

#4. What are the minimum and maximum app 'Size' in the 'COMICS' 'Category'?
#Round the answer to the nearest hundredth.
#4. Berapakah ukuran aplikasi minimum dan maksimum dalam kategori 'KOMIK'?
#Bulatkan jawaban ke dua desimal terdekat.
print(df.groupby(by = 'Category')['Size'].agg(['min', 'max']))

# Bonus 1. How many apps have a 'Rating' of over 4.5 in the 'FINANCE' 'Category'?
# Bonus 1. Berapa banyak aplikasi yang memiliki 'Rating' di atas 4,5 pada 'Kategori' 'KEUANGAN'?
temp = df[df['Rating'] > 4.5] ['Category'].value_counts()
print(temp['FINANCE'])

# Bonus 2. What is the ratio of 'Free' to 'Paid' games with a 'Rating' greater than 4.9?
# Bonus 2. Berapakah rasio antara game 'Gratis' dan 'Berbayar' dengan 'Rating' lebih besar dari 4,9?
temp = df[(df['Category'] == 'GAME') & (df['Rating'] > 4.9)]['Type'].value_counts()
print(temp['Free'] / temp['Paid'])