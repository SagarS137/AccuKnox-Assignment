"""
Data Processing and Visualization: Given a dataset containing information about students' test scores,
fetch the data from an API, calculate the average score, and create a bar chart to visualize the data.
"""
import matplotlib.pyplot as plt

def mock_api_data():
    return [
        {"name": "Amy", "scores": [80, 73, 85, 90, 51]},
        {"name": "Bob", "scores": [75, 91, 86, 83, 90]},
        {"name": "Cam", "scores": [63, 77, 81, 60, 72]},
        {"name": "Dan", "scores": [84, 93, 89, 76, 88]},
        {"name": "Ema", "scores": [90, 93, 95, 92, 99]},
        ]

def averages_plot():

    data = mock_api_data()
    names = []
    average = []

    for d in data:
        name = d["name"]
        names.append(name)
        avg_score = sum(d["scores"])/len(d["scores"])
        average.append(avg_score)

    class_avg = sum(average)/len(average)

    plt.figure(figsize=(8,6))
    bars = plt.bar(names, average, color='lightblue', edgecolor='black')
    plt.xlabel("Students")
    plt.ylabel("Scores")
    plt.title("Student Test Scores")
    plt.axhline(y=class_avg, color='red', linestyle='--', linewidth=2, label=f'Average: {class_avg:.2f}')

    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2., height + 1,f'{height}', ha='center', va='bottom')

    plt.legend()
    plt.show()

if __name__ == "__main__":
    averages_plot()