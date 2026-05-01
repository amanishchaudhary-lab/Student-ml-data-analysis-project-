import matplotlib.pyplot as plt

def plot_data(df):
    plt.figure()

    plt.hist(df["score"], bins=15)
    plt.title("Student Score Distribution")
    plt.xlabel("Score")
    plt.ylabel("Count")

    plt.show()