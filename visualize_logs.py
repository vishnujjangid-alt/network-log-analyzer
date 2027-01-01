import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the dataset and convert timestamps
df = pd.read_csv("network_logs.csv")
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Set a clean visual style for all charts
sns.set_theme(style="whitegrid")

# -------------------------------------------------
# CHART 1: Success vs. Failed Requests
# -------------------------------------------------

plt.figure(figsize =(6 ,4))
sns.countplot(data=df, x="status",palette=["#2ecc71","#e74c3c"])
plt.title("Network Requests: SUCCESS vs FAILED")
plt.xlabel("Request Status")
plt.ylabel("Number of Requests")
plt.tight_layout()
plt.savefig("chart_status.png")
plt.show()

#-------------------------------------------------
#CHART 2 Activity by Ip address
#-------------------------------------------------
plt.figure(figsize = (8,5))
ip_counts = df["source_ip"].value_counts()
sns.barplot(x=ip_counts.index, y=ip_counts.values, palette="viridis")
plt.title("Total Requests per Source IP")
plt.xlabel("Source IP")
plt.ylabel("Number of Requests")
plt.tight_layout()
plt.savefig("chart_ips.png")
plt.show()

#-------------------------------------------------
# chart 3 : Failed Request overt time (attack spikes)
#-------------------------------------------------
# FIlter only FAILED requests

failed_df =  df[df["status"] == "FAILED"].copy()
failed_df["minute"] = failed_df["timestamp"].dt.floor("min")
failed_per_min = failed_df.groupby("minute").size()

plt.figure(figsize =(10,4))
plt.plot(failed_per_min.index, failed_per_min.values ,color="#e74c3c", marker="o")
plt.title("Failed Request per minute")
plt.xlabel("Time")
plt.ylabel("Number of Failed Requests")
plt.tight_layout()
plt.savefig("chart_failed_requests.png")
plt.show()

print("Done! saved charts_status.png ,chart_ips.png , chart_timeline.png .")


