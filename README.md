# Data-cleaning-challenge-

Objective
Practice **data wrangling and preprocessing skills** by cleaning a dataset with:
- Missing values
- Inconsistent formatting
- Mixed data types

The goal is to prepare the dataset so it’s ready for analysis.

##  Project Structure

1. **Load the dataset**  
   - Uses `pandas.read_csv()` to import data.

2. **Inspect the dataset**  
   - `df.head()`, `df.info()`, `df.describe()` to understand structure.

3. **Handle missing values**  
   - Fill numeric columns with median.  
   - Fill text columns with `"Unknown"`.

4. **Standardize formatting**  
   - Strip spaces, convert text to lowercase.  
   - Normalize categorical values.

5. **Convert data types**  
   - Ensure numbers are numeric.  
   - Convert dates to `datetime`.

6. **Remove duplicates**  
   - Drop duplicate rows.

7. **Save cleaned dataset**  
   - Export to `cleaned_file.csv`.

##  How to Run
1. Install requirements:
   ```bash
   pip install pandas
