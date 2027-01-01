
import pandas as pd
from pathlib import Path

data = [
    {
        "Company_Code": "1000",
        "Fiscal_Year": 2025,
        "Document_Number": "100001",
        "Customer_Number": "C100",
        "Amount_Company_Code_Currency": 150000.00,
        "Currency": "PKR"
    },
    {
        "Company_Code": "1000",
        "Fiscal_Year": 2025,
        "Document_Number": "100002",
        "Customer_Number": "C101",
        "Amount_Company_Code_Currency": 250000.00,
        "Currency": "PKR"
    },
    {
        "Company_Code": "1000",
        "Fiscal_Year": 2025,
        "Document_Number": "100003",
        "Customer_Number": "C102",
        "Amount_Company_Code_Currency": 350000.00,
        "Currency": "PKR"
    }
]

df = pd.DataFrame(data)

output = Path("data/sap_financial_data.csv")
df.to_csv(output, index=False)

print(df)
print(f"\nCSV created: {output}")
