#!/usr/bin/env python
# coding: utf-8

# In[37]:


#import libraries
get_ipython().system('pip install kaggle')
import os
# Create the .kaggle directory if it doesn't exist
get_ipython().system('mkdir -p ~/.kaggle')


# In[9]:


#download data set from kaggle
get_ipython().system('kaggle datasets download ankitbansal06/retail-orders -f orders.csv')


# In[29]:


# import and isntall all libarray
import pandas as pd
import sqlalchemy
pip install pandas
pip install sqlalchemy pymysql


# In[14]:


#read data from the file and handle null values
df = pd.read_csv('orders.csv',na_values=['Not Available','unknown'])
df['Ship Mode'].unique() #read data from the file and handle null values


# In[16]:


#rename columns names ..make them lower case and replace space with underscore
df.rename(columns={'Order Id':'order_id', 'City':'city'})
df.columns=df.columns.str.lower()
df.columns=df.columns.str.replace(' ','_')
df.head(5)


# In[18]:


#derive new columns discount , sale price and profit
df['discount']=df['list_price']*df['discount_percent']*.01
df['sale_price']= df['list_price']-df['discount']
df['profit']=df['sale_price']-df['cost_price']
df


# In[23]:


#convert order date from object data type to datetime
df['order_date']=pd.to_datetime(df['order_date'],format="%Y-%m-%d")
df.dtypes


# In[27]:


df


# In[34]:


pip install sqlalchemy pymysql


# In[ ]:





# In[36]:


import sqlalchemy as sal

engine = sal.create_engine(
    "mysql+pymysql://root:1896120Rifat@localhost:3306/etl_practice"
)

# use context manager to avoid open connections
with engine.connect() as conn:
    df.to_sql(
        name='df_orders',
        con=conn,
        index=False,
        if_exists='append'
    )
print("Data successfully loaded into MySQL")


# In[ ]:




