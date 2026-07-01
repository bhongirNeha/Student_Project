#STEP 1
##IMPORTING LIBRARIES

import json
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

#STEP 2
##LOADING DATASET

df = pd.read_json('hospital_patients.json')
df

#STEP 3
## DATASET EXPLORATION

df.head()
df.tail()
df.shape
df.info()
df.describe()
df.columns
df.dtypes
df.sample()
df.isnull()
df.isnull().sum()
df.duplicated()
df.duplicated().sum()

#STEP 4
## DATA CLEANING
#Renaming column name.
df = df.rename(columns ={'Bill_Amount' : 'Total_Bill'})
df.columns

#Changing datatypes.
insurance_mapping = {'Yes' : True,
                     'No' : False}
df['Insurance'].map(
    insurance_mapping
)


#STEP 5
##DESCRIPTIVE STATISTICS
print('Average Age:', np.mean(df['Age']))
print('Median Age:', np.median(df['Age']))
print('Frequency of disease:',df['Disease'].mode())
print('Maximum bill:', np.max(df['Total_Bill']))
print('Minimum bill:', np.min(df['Total_Bill']))
print('Variance:', np.var(df['Total_Bill']))
print('Standard deviation of Age:', np.std(df['Age']))
print('Total count:', df['Total_Bill'].count())
print('Unique values:',df['City'].unique())

#STEP 6
##FILTERING
print(
    df[
    (df['Age'] > 30) &
    (df['Total_Bill'] > 100000)
    ]
)
df['Department']
df[df['Department'] == 'Cardiology']

#STEP 7
df.columns
#Ascending Order
df.sort_values(
    'Age',
    ascending =True
    )
#Descending order
df.sort_values(
    'Total_Bill',
    ascending = False
    
)

#STEP 8
##GROUPING
department_bill = df.groupby('Department')['Total_Bill'].sum()
department_bill

city_bill = df.groupby('City')['Total_Bill'].mean()
city_bill
df.columns

insurance_count = df.groupby('Insurance')['City'].count()
insurance_count 

#STEP 9
##AGGREGATION
sum_bill = df['Total_Bill'].sum()
sum_bill

mean_bill = df['Total_Bill'].mean()
mean_bill

max_bill = df['Total_Bill'].max()
max_bill

min_bill = df['Total_Bill'].min()
min_bill

total_count = df['Total_Bill'].count()
total_count
df.columns
print(
    df.groupby('Department').agg({
    'Total_Bill': ['mean', 'max', 'min', 'sum', 'count'],
    'Age': ['mean', 'max', 'min']
})
)

#STEP 10
##Visualization

### Histogram
sns.histplot(
    data = df,
    x='Total_Bill',
    bins=12,
    kde=False
)
plt.title('Distribution of Total Bill')
plt.show()

###INSIGHTS
#Histogram shows the distribution of the data.
#Here, the total bill distribution can be seen.
#Highest bill is in the range of 80000-90000 followed by 120000-130000.


###BAR CHART
city_count = df['City'].value_counts()
city_count
plt.bar(city_count.index,city_count.values)
plt.title('Comparision of Different Cities')
plt.xlabel('Cities')
plt.ylabel('Count')
bar_chart_path = 'Cities_bar.png'
plt.savefig(bar_chart_path, bbox_inches = 'tight')
plt.close()
#INTERPRETATION
#Banglore shows the highest total records followed by PUNE.
#Delhi shows the least records.


###BOX PLOT
sns.boxplot(
    data=df,
    x='Disease',
    y='Age',
)
plt.title('Age VS Diseases')
plt.show()
###INTERPRETATION
#There are no age outliers present.


###Pie Chart
department_count = df['Department'].value_counts()
department_count
plt.pie(department_count,
        labels=department_count.index,
        autopct='%1.1f%%')
plt.title('Total counts of Department')
plt.show()
###INTERPRETATION
#It shows the department wise total count.
#Orthopedic showing the highest percentage follwed by cardiology Department.