# Simulate a 30-day dataset of 4 stores/cities by creating a 1D
# NumPy array of 120 random values and reshaping it into a
# (30, 4) matrix (plus a (3, 10, 4) weekly view).
# Compute row-wise/column-wise statistics (sum, mean, std,
# argmax), extract specific week/store slices, use boolean
# indexing to isolate outliers above the 90th percentile, apply
# broadcasting to normalize/convert values (e.g., percentage
# share or tax), and replace invalid values with masked
# medians.



import numpy as np

# 1. Generate 120 random values
data = np.random.randint(100, 1000, 120)

# 2. Reshape into 30 x 4 matrix
sales = data.reshape(30, 4)

print("30 Days Sales Data:\n", sales)

# 3. Weekly view (3 weeks x 10 days x 4 stores)
weekly = sales.reshape(3, 10, 4)
print("\nWeekly View:\n", weekly)

# 4. Row-wise statistics
print("\nDaily Sum:", sales.sum(axis=1))
print("Daily Mean:", sales.mean(axis=1))
print("Daily Std:", sales.std(axis=1))
print("Best Store Each Day:", sales.argmax(axis=1))

# 5. Column-wise statistics
print("\nStore Total:", sales.sum(axis=0))
print("Store Mean:", sales.mean(axis=0))
print("Store Std:", sales.std(axis=0))
print("Best Day of Each Store:", sales.argmax(axis=0))

# 6. Extract specific slices
print("\nFirst Week:\n", weekly[0])
print("Store 1 Sales:\n", sales[:, 0])
print("Store 2, First 5 Days:\n", sales[:5, 1])

# 7. Boolean indexing (90th percentile)
limit = np.percentile(sales, 90)
outliers = sales[sales > limit]

print("\n90th Percentile:", limit)
print("Outliers:", outliers)

# 8. Broadcasting: Percentage share
share = sales / sales.sum(axis=1, keepdims=True) * 100
print("\nDaily Percentage Share:\n", share.round(2))

# Tax calculation using broadcasting
tax = sales * 0.18
print("\n18% Tax:\n", tax)

# 9. Invalid values and masked median
sales = sales.astype(float)
sales[0, 0] = np.nan
sales[2, 1] = np.nan
sales[5, 2] = np.nan

print("\nData with Invalid Values:\n", sales)

median = np.nanmedian(sales, axis=0)
invalid = np.isnan(sales)

sales = np.where(invalid, median[None, :], sales)

print("\nAfter Replacing Invalid Values:\n", sales)
print("\nAnalysis Completed!")
