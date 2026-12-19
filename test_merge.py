import pandas as pd
from combiner_engine import combine_dataframes, validate_columns

# 1. Create matching tables
df_north = pd.DataFrame({"Site_ID": ["N1"], "Region": ["North"], "Status": ["Active"]})
df_south = pd.DataFrame({"Site_ID": ["S1"], "Region": ["South"], "Status": ["Active"]})

# 2. Create a mismatched table (missing 'Status', extra 'Frequency')
df_west = pd.DataFrame({"Site_ID": ["W1"], "Region": ["West"], "Frequency": ["1800MHz"]})

# Test Case 1: Matching
valid, warnings = validate_columns({"North.xlsx": df_north, "South.xlsx": df_south})
print("Test 1 (Matching) -> Is Valid:", valid, "| Warnings:", warnings)

# Test Case 2: Mismatched
valid, warnings = validate_columns({"North.xlsx": df_north, "West.xlsx": df_west})
print("Test 2 (Mismatched) -> Is Valid:", valid, "| Warnings:", warnings)