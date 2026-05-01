from data_generator import generate_data
from analysis import analyze_data
from visualization import plot_data
from model import train_model

def main():
    print("🚀 Generating Data...")
    df = generate_data()

    print("📊 Analyzing Data...")
    df = analyze_data(df)

    print("📈 Plotting Data...")
    plot_data(df)

    print("🤖 Training ML Model...")
    model, encoder = train_model(df)

    # prediction example
    sample = [[5, 85, 90]]
    prediction = model.predict(sample)

    print("\n🎯 Sample Prediction:", encoder.inverse_transform(prediction))

if __name__ == "__main__":
    main()