import matplotlib.pyplot as plt
import seaborn as sns

def plot_anomaly_scores(scores):
    sns.histplot(scores, bins=50)
    plt.title("Anomaly Score Distribution")
    plt.xlabel("Score")
    plt.ylabel("Frequency")
    plt.show()
