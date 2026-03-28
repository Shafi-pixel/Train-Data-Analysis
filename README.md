# 🚆 Train Data Analysis & Engineering Project

> A complete data analysis pipeline built using Python to explore, clean, and visualize railway operational data.

---

## 📌 Project Overview

This project was developed as part of a Data Engineering Internship to analyze a real-world railway dataset. The goal was to perform data cleaning, transformation, aggregation, and visualization to extract meaningful insights.

---

## 🛠️ Tech Stack

- **Python**
- **Pandas** – Data manipulation & cleaning  
- **Matplotlib** – Data visualization  
- **Seaborn** – Advanced visualization  

---

## 📂 Dataset Details

The dataset contains information about train operations including:

- Train Number & Name  
- Source Station  
- Destination Station  
- Days of Operation  

---

## ⚙️ Key Features & Implementation

### 🔹 Data Exploration
- Loaded dataset and inspected structure
- Identified data types and checked for missing values

### 🔹 Data Cleaning
- Handled missing values
- Standardized station names (uppercase formatting)
- Ensured consistent data format

### 🔹 Data Transformation
- Filtered trains based on specific conditions (e.g., day-wise filtering)
- Created new features such as `day_type` (Weekday / Weekend)

### 🔹 Data Aggregation
- Calculated number of trains per station
- Identified most frequent source and destination stations
- Computed average train distribution

### 🔹 Data Visualization
- Top 10 busiest source stations (Bar Chart)
- Train distribution across days (Count Plot)
- Journey distribution trends

---

## 📊 Key Insights

- Certain stations have significantly higher train traffic (hub stations)
- Train operations are fairly consistent across weekdays
- Slight variation observed in weekend operations
- Clear distribution patterns visible through visualization

---

## 📁 Project Structure
train-data-analysis/ │── train_analysis.py             
# Main Python script │── Railway_info.csv              
# Raw dataset │── cleaned_train_data.csv        
# Processed dataset │── train_per_source.png          
# Top stations visualization │── trains_per_day.png            
# Day-wise distribution │── journey_distribution.png      
# Pattern analysis

---

## 🚀 How to Run

```bash
pip install pandas matplotlib seaborn
python train_analysis.py
