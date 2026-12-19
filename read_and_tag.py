import pandas as pd
df_north=pd.read_excel("sample_data/north_region.xlsx",sheet_name="Sites")
df_south=pd.read_excel("sample_data/south_region.xlsx",sheet_name="Sites")
df_north["source_file"]="north_region.xlsx"
df_south["source_file"]="south_region.xlsx"
combined_df=pd.concat([df_north,df_south],ignore_index=True)
print(combined_df)
