import pandas as pd

# Load the customer churn dataset
file_path = r"C:\Users\hp\OneDrive\Documents\Customer Churn Analysis\Dataset\WA_Fn-UseC_-Telco-Customer-Churn.csv"

df = pd.read_csv(file_path, na_values=[" ", ""])

# Display basic dataset information
print("CUSTOMER CHURN DATASET")
print("---------------------")

print("Total Customers:", len(df))
print("Total Columns:", len(df.columns))

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

# Overall churn analysis
print("\nOVERALL CHURN ANALYSIS")
print("----------------------")

churn_counts = df["Churn"].value_counts()
print(churn_counts)

churn_percentage = df["Churn"].value_counts(normalize=True) * 100

print("\nChurn Percentage:")
print(churn_percentage.round(2))

# Churn by contract type
print("\nCHURN BY CONTRACT TYPE")
print("----------------------")

contract_churn = pd.crosstab(
    df["Contract"],
    df["Churn"],
    normalize="index"
) * 100

print(contract_churn.round(2))

# Churn by internet service
print("\nCHURN BY INTERNET SERVICE")
print("-------------------------")

internet_churn = pd.crosstab(
    df["InternetService"],
    df["Churn"],
    normalize="index"
) * 100

print(internet_churn.round(2))

# Churn by payment method
print("\nCHURN BY PAYMENT METHOD")
print("-----------------------")

payment_churn = pd.crosstab(
    df["PaymentMethod"],
    df["Churn"],
    normalize="index"
) * 100

print(payment_churn.round(2))

# Churn by tenure group
print("\nCHURN BY TENURE GROUP")
print("---------------------")

df["TenureGroup"] = pd.cut(
    df["tenure"],
    bins=[-1, 12, 24, 48, 72],
    labels=["0-12 Months", "13-24 Months", "25-48 Months", "49-72 Months"]
)

tenure_churn = pd.crosstab(
    df["TenureGroup"],
    df["Churn"],
    normalize="index"
) * 100

print(tenure_churn.round(2))

# Average monthly charges by churn
print("\nAVERAGE MONTHLY CHARGES BY CHURN")
print("--------------------------------")

charges_analysis = df.groupby("Churn")["MonthlyCharges"].mean()

print(charges_analysis.round(2))

# Churn by gender
print("\nCHURN BY GENDER")
print("---------------")

gender_churn = pd.crosstab(
    df["gender"],
    df["Churn"],
    normalize="index"
) * 100

print(gender_churn.round(2))

# Churn by senior citizen status
print("\nCHURN BY SENIOR CITIZEN STATUS")
print("--------------------------------")

senior_churn = pd.crosstab(
    df["SeniorCitizen"],
    df["Churn"],
    normalize="index"
) * 100

print(senior_churn.round(2))

# Churn by online security
print("\nCHURN BY ONLINE SECURITY")
print("------------------------")

security_churn = pd.crosstab(
    df["OnlineSecurity"],
    df["Churn"],
    normalize="index"
) * 100

print(security_churn.round(2))

# Churn by tech support
print("\nCHURN BY TECH SUPPORT")
print("---------------------")

support_churn = pd.crosstab(
    df["TechSupport"],
    df["Churn"],
    normalize="index"
) * 100

print(support_churn.round(2))

# Churn by paperless billing
print("\nCHURN BY PAPERLESS BILLING")
print("--------------------------")

billing_churn = pd.crosstab(
    df["PaperlessBilling"],
    df["Churn"],
    normalize="index"
) * 100

print(billing_churn.round(2))

# Churn by partner status
print("\nCHURN BY PARTNER STATUS")
print("-----------------------")

partner_churn = pd.crosstab(
    df["Partner"],
    df["Churn"],
    normalize="index"
) * 100

print(partner_churn.round(2))

# Churn by dependents
print("\nCHURN BY DEPENDENTS")
print("-------------------")

dependents_churn = pd.crosstab(
    df["Dependents"],
    df["Churn"],
    normalize="index"
) * 100

print(dependents_churn.round(2))

# Churn by multiple lines
print("\nCHURN BY MULTIPLE LINES")
print("-----------------------")

multiple_lines_churn = pd.crosstab(
    df["MultipleLines"],
    df["Churn"],
    normalize="index"
) * 100

print(multiple_lines_churn.round(2))

# Churn by online backup
print("\nCHURN BY ONLINE BACKUP")
print("----------------------")

backup_churn = pd.crosstab(
    df["OnlineBackup"],
    df["Churn"],
    normalize="index"
) * 100

print(backup_churn.round(2))

# Churn by device protection
print("\nCHURN BY DEVICE PROTECTION")
print("--------------------------")

device_churn = pd.crosstab(
    df["DeviceProtection"],
    df["Churn"],
    normalize="index"
) * 100

print(device_churn.round(2))

# Churn by Streaming TV
print("\nCHURN BY STREAMING TV")
print("---------------------")

streaming_tv_churn = pd.crosstab(
    df["StreamingTV"],
    df["Churn"],
    normalize="index"
) * 100

print(streaming_tv_churn.round(2))

# Churn by streaming movies
print("\nCHURN BY STREAMING MOVIES")
print("-------------------------")

streaming_movies_churn = pd.crosstab(
    df["StreamingMovies"],
    df["Churn"],
    normalize="index"
) * 100

print(streaming_movies_churn.round(2))

# Final customer churn summary
print("\nFINAL CUSTOMER CHURN SUMMARY")
print("-----------------------------")

print("Total Customers:", len(df))
print("Churned Customers:", (df["Churn"] == "Yes").sum())
print("Retained Customers:", (df["Churn"] == "No").sum())

print(
    "Average Monthly Charges:",
    round(df["MonthlyCharges"].mean(), 2)
)

import matplotlib.pyplot as plt

# Overall customer churn distribution
churn_counts = df["Churn"].value_counts()

plt.figure(figsize=(7, 5))
plt.pie(
    churn_counts,
    labels=churn_counts.index,
    autopct="%1.2f%%",
    startangle=90
)

plt.title("Overall Customer Churn Distribution")
plt.savefig("overall_churn_distribution.png", dpi=300)
plt.show()

# Churn by contract type chart

contract_churn = pd.crosstab(
    df["Contract"],
    df["Churn"],
    normalize="index"
) * 100

contract_churn.plot(
    kind="bar",
    figsize=(8, 5)
)

plt.title("Customer Churn by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Percentage")
plt.xticks(rotation=0)
plt.legend(title="Churn")
plt.tight_layout()

plt.savefig("churn_by_contract.png", dpi=300)
plt.show()

# Churn by Internet Service chart

internet_churn = pd.crosstab(
    df["InternetService"],
    df["Churn"],
    normalize="index"
) * 100

internet_churn.plot(
    kind="bar",
    figsize=(8, 5)
)

plt.title("Customer Churn by Internet Service")
plt.xlabel("Internet Service")
plt.ylabel("Percentage")
plt.xticks(rotation=0)
plt.legend(title="Churn")
plt.tight_layout()

plt.savefig(
    r"C:\Users\hp\OneDrive\Documents\Customer Churn Analysis\Screenshots\Python_Analysis\churn_by_internet_service.png",
    dpi=300
)

plt.show()