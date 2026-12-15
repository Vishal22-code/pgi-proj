#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np

print(np.__version__)


# In[2]:


import numpy as np

numbers = np.array([10, 20, 30, 40, 50])

print(numbers)
print("Total:", np.sum(numbers))
print("Average:", np.mean(numbers))


# In[3]:


import numpy as np

students = np.array([
    "Arun", "Priya", "Ravi", "Divya", "Kumar",
    "Meena", "Ajay", "Nisha", "Vijay", "Kavya"
])

marks = np.array([
    85, 92, 45, 78, 95, 32, 67, 88, 55, 76
])

print("STUDENT PERFORMANCE REPORT")
print("--------------------------")

print("Total Students:", len(students))
print("Total Marks:", np.sum(marks))
print("Average Marks:", np.mean(marks))
print("Highest Marks:", np.max(marks))
print("Lowest Marks:", np.min(marks))

topper = np.argmax(marks)
print("Topper Name:", students[topper])
print("Topper Marks:", marks[topper])

print("\nPassed Students:")
print(students[marks >= 50])

print("\nFailed Students:")
print(students[marks < 50])

print("\nStudents Scoring Above 80:")
print(students[marks > 80])

print("\nSorted Marks:")
print(np.sort(marks))

print("\nGrade Analysis:")
grades = np.where(marks >= 90, "A",
         np.where(marks >= 75, "B",
         np.where(marks >= 50, "C", "F")))

for i in range(len(students)):
    print(students[i], marks[i], grades[i])


# In[4]:


import numpy as np

# Creating Arrays
names = np.array(["Arun", "Priya", "Ravi", "Divya", "Kumar"])
values = np.array([85, 92, 45, 78, 95])

print("ANALYSIS REPORT")
print("----------------------")

# Basic Statistics
print("Total:", np.sum(values))
print("Average:", np.mean(values))
print("Maximum:", np.max(values))
print("Minimum:", np.min(values))

# Maximum and Minimum Position
print("Highest Value Name:", names[np.argmax(values)])
print("Lowest Value Name:", names[np.argmin(values)])

# Filtering using Conditions
print("Values Above 80:")
print(names[values > 80])

print("Values Below 50:")
print(names[values < 50])

print("Values Between 50 and 80:")
print(names[(values >= 50) & (values <= 80)])

# Sorting
print("Sorted Values:")
print(np.sort(values))

# Unique Values
print("Unique Values:")
print(np.unique(values))

# Array Operations
bonus = values * 0.10
total = values + bonus

print("Bonus:", bonus)
print("Total After Bonus:", total)

# Difference
print("Difference:", np.max(values) - np.min(values))

# Conditional Classification
result = np.where(values >= 50, "Pass", "Fail")
print("Results:", result)

# Grade Calculation
grades = np.where(values >= 90, "A",
         np.where(values >= 75, "B",
         np.where(values >= 50, "C", "F")))

print("Grades:", grades)

# Display Individual Records
print("\nFINAL REPORT")
for i in range(len(names)):
    print(names[i], values[i], grades[i])


# In[5]:


import numpy as np

a = np.array([85, 92, 45, 78, 95])

print("Total:", np.sum(a))
print("Mean:", np.mean(a))
print("Max:", np.max(a))
print("Min:", np.min(a))


# In[6]:


import numpy as np

a = np.array([25, 20, 18, 28, 15])

print("Good Attendance:", a[a >= 25])
print("Low Attendance:", a[a < 20])


# In[7]:


import numpy as np

a = np.array([10000, 15000, 12000, 18000, 20000])

print("Total Sales:", np.sum(a))
print("Average:", np.mean(a))
print("Difference:", np.max(a) - np.min(a))


# In[8]:


import numpy as np

a = np.array([20000, 25000, 30000, 22000])

bonus = a * 0.10
total = a + bonus

print("Salary:", a)
print("Bonus:", bonus)
print("Total Salary:", total)


# In[9]:


import numpy as np

a = np.array([50, 30, 20, 50, 30])

print("Sorted:", np.sort(a))
print("Unique:", np.unique(a))


# In[10]:


import numpy as np

a = np.array([5000, 2000, 8000, 3000, 10000])

print("High Purchase:", a[a >= 5000])
print("Low Purchase:", a[a < 5000])
print("Total:", np.sum(a))
print("Average:", np.mean(a))


# In[11]:


import numpy as np

age = np.array([25, 65, 45, 70, 30])
temp = np.array([98, 101, 99, 102, 98])

print("Senior Patients:", age[age > 60])
print("High Temperature:", temp[temp > 100])


# In[12]:


import numpy as np

a = np.array([85, 92, 35, 78, 45])

grade = np.where(a >= 90, "A",
        np.where(a >= 75, "B",
        np.where(a >= 50, "C", "F")))

print("Grades:", grade)
print("Pass:", a[a >= 50])
print("Fail:", a[a < 50])


# In[13]:


import numpy as np

a = np.array([30, 32, 29, 35, 33, 31, 28])

print("Mean:", np.mean(a))
print("Maximum:", np.max(a))
print("Minimum:", np.min(a))


# In[14]:


import numpy as np

a = np.array([2500000, 3500000, 2000000, 5000000, 4000000])

print("Mean Price:", np.mean(a))
print("Maximum:", np.max(a))
print("Minimum:", np.min(a))
print("Total Price:", np.sum(a))
print("Difference:", np.max(a) - np.min(a))


# In[ ]:




