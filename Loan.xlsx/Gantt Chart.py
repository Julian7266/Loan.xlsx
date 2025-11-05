import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import datetime


loan_data = pd.read_excel("Loan.xlsx")


loan_data.columns = loan_data.columns.str.strip()


loan_data['Start Date'] = datetime.datetime(2024, 1, 1)
loan_data['End Date'] = loan_data['Start Date'] + pd.to_timedelta(loan_data['Number of Years'] * 365, unit='D')


print(loan_data.columns)


fig, ax = plt.subplots(figsize=(10, 6))                      
colors = plt.cm.tab20.colors


for i, row in loan_data.iterrows():
    ax.barh(row['Name'],(row['End Date'] - row['Start Date']).days, left=row['Start Date'], color=colors[i%len(colors)], height=0.5)


ax.set_xlabel("Timeline")
ax.set_ylabel("Names")
ax.set_title("Gantt Chart for Loan Duraion")

ax.xaxis_date()
ax.xaxis.set_major_locator(mdates.YearLocator(1))
ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()
