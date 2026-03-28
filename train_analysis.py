import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==============================
# STEP 1: LOAD DATA
# ==============================
df = pd.read_csv("Railway_Info.csv")

print("First 10 rows:\n", df.head(10))
print("\nColumns:\n", df.columns)

print("\nData Info:\n")
print(df.info())

print("\nMissing Values:\n", df.isnull().sum())

# ==============================
# STEP 2: FIX COLUMN NAMES (AUTO DETECT)
# ==============================
# Convert column names to lowercase
df.columns = df.columns.str.lower()

# Try to detect correct column names
source_col = [col for col in df.columns if 'source' in col][0]
destination_col = [col for col in df.columns if 'dest' in col][0]
day_col = [col for col in df.columns if 'day' in col][0]

print("\nDetected Columns:")
print("Source:", source_col)
print("Destination:", destination_col)
print("Day:", day_col)

# ==============================
# STEP 3: BASIC STATISTICS
# ==============================
print("\nTotal Trains:", len(df))

print("Unique Source Stations:", df[source_col].nunique())
print("Unique Destination Stations:", df[destination_col].nunique())

print("\nMost Common Source:\n", df[source_col].value_counts().head(1))
print("\nMost Common Destination:\n", df[destination_col].value_counts().head(1))

# ==============================
# STEP 4: DATA CLEANING
# ==============================
df.fillna("Unknown", inplace=True)

df[source_col] = df[source_col].astype(str).str.upper()
df[destination_col] = df[destination_col].astype(str).str.upper()

print("\nAfter Cleaning:\n", df.head())

# ==============================
# STEP 5: DATA FILTERING
# ==============================
saturday_trains = df[df[day_col] == "Saturday"]
print("\nSaturday Trains:\n", saturday_trains.head())

# Example: DELHI trains
delhi_trains = df[df[source_col] == "DELHI"]
print("\nDelhi Trains:\n", delhi_trains.head())

# ==============================
# STEP 6: GROUPING & AGGREGATION
# ==============================
train_count = df.groupby(source_col).size()
print("\nTrain Count per Source:\n", train_count)

avg_trains = df.groupby([source_col, day_col]).size().mean()
print("\nAverage Trains:", avg_trains)

# ==============================
# STEP 7: DATA ENRICHMENT
# ==============================
def categorize_day(day):
    if str(day).lower() in ["saturday", "sunday"]:
        return "Weekend"
    else:
        return "Weekday"

df['day_type'] = df[day_col].apply(categorize_day)

print("\nDay Type Added:\n", df[[day_col, 'day_type']].head())

# ==============================
# STEP 8: VISUALIZATION
# ==============================
plt.figure()
train_count.plot(kind='bar')
plt.title("Trains per Source Station")
plt.xlabel("Source Station")
plt.ylabel("Number of Trains")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("train_per_source.png")
plt.show()

plt.figure()
sns.countplot(x=day_col, data=df)
plt.title("Trains per Day")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("trains_per_day.png")
plt.show()

# ==============================
# STEP 9: PATTERN ANALYSIS
# ==============================
plt.figure()
df[day_col].value_counts().plot(kind='bar')
plt.title("Journey Distribution Across Days")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("journey_distribution.png")
plt.show()

# ==============================
# STEP 10: SAVE CLEANED DATA
# ==============================
df.to_csv("cleaned_train_data.csv", index=False)

print("\nProject Completed Successfully!")