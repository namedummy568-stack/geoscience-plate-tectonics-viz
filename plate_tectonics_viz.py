
import pandas as pd
import plotly.express as px

def load_geological_data(filepath):
    """
    Loads geological data from a specified CSV file.
    Assumes the CSV contains columns like 'latitude', 'longitude', 'plate_id', 'velocity'.
    """
    try:
        data = pd.read_csv(filepath)
        return data
    except FileNotFoundError:
        print(f"Error: File not found at {filepath}")
        return None

def render_interactive_plate_movement(data):
    """
    Renders an interactive 3D scatter plot of plate movements.
    """
    if data is None or data.empty:
        print("No data to render.")
        return

    fig = px.scatter_geo(data,
                         lat='latitude',
                         lon='longitude',
                         color='plate_id',
                         size='velocity',
                         hover_name='plate_id',
                         projection='orthographic',
                         title='Interactive Plate Tectonics Visualization')
    fig.show()

def main():
    # Synthetic data for demonstration
    synthetic_data = {
        'latitude': [0, 10, -20, 30, -40],
        'longitude': [0, 20, -30, 40, -50],
        'plate_id': ['Pacific', 'North American', 'Eurasian', 'African', 'Antarctic'],
        'velocity': [5, 3, 2, 4, 1]
    }
    df = pd.DataFrame(synthetic_data)

    # In a real scenario, you would load data from a file:
    # geological_data = load_geological_data('path/to/your/geological_data.csv')

    render_interactive_plate_movement(df)

if __name__ == "__main__":
    main()
