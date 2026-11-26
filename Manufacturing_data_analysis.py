#!/usr/bin/env python
# coding: utf-8

# In[4]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
#import seaborn as sns
df = pd.read_csv(
    r"C:\Users\skuik\Downloads\Production_Data_Quality_Analysis - Sheet1.csv"
)


# In[5]:


df.head()


# In[18]:


df.info()


# In[19]:


df.describe()


# In[25]:


df.shape


# In[24]:


df.columns


# In[27]:


# Find missing values in each 
df.isnull().sum()


# In[28]:


# calculate the % of missing values
df.isnull().mean()*100


# In[30]:


# Find duplicate records#
df.duplicated().sum()


# In[31]:


# Find duplicate Batch_id
df[df.duplicated(subset='Batch_ID',keep=False)] ## remember two df's


# In[32]:


df.duplicated(subset='Batch_ID',keep=False)


# In[33]:


#Clean product names, removing white/etra spaces and standard capitalize
df["Product"] = df["Product"].str.strip().str.title()


# In[34]:


df.tail()


# In[35]:


# Remove duplicates from BatchID keeping 1st appeared
df = df.drop_duplicates(subset="Batch_ID", keep="first")


# In[43]:


#Convert dates:
df["Production_Date"]= pd.to_datetime(df["Production_Date"],format='mixed',errors=' coerce')
# For Cleaning and repalcing numerical column Temperature_C
df["Temperature_C"] = pd.to_numeric(
    df["Temperature_C"].astype("string").str.replace(
        r"[^0-9.\-]", "", regex=True
    ),
    errors="coerce"
)


# In[9]:


# Use mode, most frequent values to fill missing values at Temperature_C column
df["Temperature_C"]= df["Temperature_C"].fillna(df["Temperature_C"].mode())



# In[46]:


df.head()


# In[6]:


# Convert dates:
import pandas as pd
df["Production_Date"] = pd.to_datetime(
    df["Production_Date"],
    format="mixed",
    errors="coerce"
)


# In[7]:


df.tail()


# In[10]:


# Cleaning numeric column pH
df["pH"] = pd.to_numeric(df["pH"], errors="coerce")


# In[11]:


df.head()


# In[12]:


# Removing % from yield %
df["Yield_Percent"] = pd.to_numeric(
    df["Yield_Percent"].astype("string").str.replace(
        "%", "", regex=False
    ),
    errors="coerce"
)


# In[15]:


# Use median for numrical columns missing value replace, by checking using df.info() , dtype for Temperature_C string so median doesn't work. only Mode.
###df["Temperature_C"] = df["Temperature_C"].fillna(
    #df["Temperature_C"].median())###

df["pH"] = df["pH"].fillna(df["pH"].median())

df["Yield_Percent"] = df["Yield_Percent"].fillna(
    df["Yield_Percent"].median()
)


# In[14]:


df.info(

)


# In[16]:


df["Temperature_C"].dtype# use singular on any column


# In[18]:


df.dtypes # Use plural on whole data


# In[23]:


# Changing columns data type using to_numeric( types) very imp use case
df["Temperature_C"] = pd.to_numeric(df["Temperature_C"], errors= 'coerce')


# In[24]:


df.dtypes


# In[25]:


# Convert into float data types using df["Column"].astype(float)
df["Temperature_C"] = df["Temperature_C"].astype(float)## This only change Numeric columns to Float


# In[26]:


df.dtypes


# In[27]:


# Selecting columns with numeric datatypes using df.select_dtypes(include="number")
df1= df.select_dtypes(include="number")


# In[28]:


df1.head()# only numeric column


# In[29]:


# Exporting as clean CSV file, it goes here in file sectons.
df.to_csv("manufacturing_quality_cleaned.csv", index=False)


# In[33]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
#import seaborn as sns--- not compatible or recognized here
'''sns.scatterplot(
    data=df,
    x="Temperature_C",
    y="Yield_Percent",
    hue="Product"
)

plt.title("Temperature vs Yield")
plt.show()'''


# In[35]:


# check if csv file is there
#os.listdir()


# In[36]:


# Plotting average yield by product, bar digram
df.groupby("Product")["Yield_Percent"].mean().plot(
    kind="bar"
)# In simple way remember as df.plt(kind="bar")

plt.ylabel("Average Yield (%)")
plt.title("Average Yield by Product")
plt.show()


# In[37]:


# Histogram for yield
plt.hist(df["Yield_Percent"], bins=20)
plt.xlabel("Yield (%)")
plt.ylabel("Number of Batches")
plt.title("Manufacturing Yield Distribution")
plt.show()


# In[38]:


#Calculate Correlation, 3 numeric columns together 
df[["Temperature_C", "pH", "Yield_Percent"]].corr()


# In[43]:


#Use cases for Numpy, NumPy is especially useful for numerical and statistical analysis.
# first computing new variable from given variable in pandas and converting df to numpy.i.e arrays USING structure df.to_numpy()
temperature = df["Temperature_C"].to_numpy() # COLUMN ALWWAYS IN ""
print(np.median(temperature))


# In[44]:


temperature = df["Temperature_C"].to_numpy()

print(np.mean(temperature))
print(np.median(temperature))
print(np.std(temperature))
print(np.min(temperature))
print(np.max(temperature))


# In[51]:


df2 = pd.read_csv("manufacturing_quality_cleaned.csv")# I thought it was clean export but not
df2.info()


# In[49]:


temperature = df2["Temperature_C"].fillna(0).to_numpy()# This is how to chnage to arrays first and replac all null by 0 inpace of nan


# In[50]:


print(np.mean(temperature))
print(np.median(temperature))
print(np.std(temperature))
print(np.min(temperature))
print(np.max(temperature))


# In[52]:


np.sum(temperature)


# In[56]:


np.percentile(temperature,25)
np.percentile(temperature,75)
#np.unique(df['Product'])


# In[60]:


#np.unique(df2[" temperature "])
#np.unique(df2["Product"]), not supported between str and float


# In[61]:


df2.describe()## only numeric column dealt by dscribe


# In[62]:


df2['pH'].dtype


# In[63]:


df2.dtypes


# In[64]:


df2.info()


# In[66]:


# still null values in Product and Tempearture_C so I want to fill Mode in Product and Median in Temp and chk if filled correctly
df2["Product"] = df2["Product"].fillna(df2["Product"].mode()[0]) # use of fillna()
df2["Temperature_C"]=df2["Temperature_C"].fillna(df2["Temperature_C"].median())


# In[67]:


df2.info()


# In[69]:


# Now df2 is cleaned , nan replaced by mode and median, exporting
#print(df2)



# In[74]:


df2.to_csv('Manufactruring_quality_analysis.csv', index=False)


# In[76]:


#df2.to_excel("Cleaned_Production_Data.xlsx", index=False), error for engine 


# In[81]:


#python -m pip install openpyxl


# In[80]:


'''df2.to_excel(
    "Cleaned_Production_Data.xlsx",
    index=False,
    engine="openpyxl"
)'''


# In[ ]:




