# Weather-io

A Flask web application that displays real-time weather conditions for a specified location using the OpenWeatherMap API.

## Features

-   Fetches current weather data for any specified city, state, and country.
-   Displays temperature, "feels like" temperature, humidity, and a general weather description.
-   Shows a corresponding weather icon for the current conditions.
-   Clean user interface with an animated gradient background.

## Technologies Used

-   **Backend:** Python, Flask
-   **API:** OpenWeatherMap Geocoding and Current Weather Data APIs
-   **Frontend:** HTML, CSS, Bootstrap
-   **Libraries:** `requests`, `python-dotenv`

## Setup and Installation

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Zuhayr-Khan-Sherwani/Weather-App.git
cd Weather-App
```

### 2. Create a Virtual Environment and Install Dependencies

It is recommended to use a virtual environment to manage project dependencies.

```bash
# Create a virtual environment
python -m venv venv

# Activate the virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
.\venv\Scripts\activate

# Install the required packages
pip install -r requirements.txt
```

### 3. Set Up Environment Variables

This project requires an API key from OpenWeatherMap.

1.  Sign up for a free account on [OpenWeatherMap](https://openweathermap.org/api) and get your API key.
2.  Create a file named `.env` in the root directory of the project.
3.  Add your API key to the `.env` file in the following format:

    ```
    API_KEY=YOUR_API_KEY
    ```

### 4. Run the Application

Start the Flask development server with the following command:

```bash
python app.py
```

### 5. Access the Application

Open your web browser and navigate to `http://127.0.0.1:5000` to view the application.

## Usage

1.  On the main page, you will see input fields for **City**, **State Code**, and **Country Code**.
2.  Enter the details for the location you want to check.
3.  Click the **Search** button.
4.  The page will update to display the current weather conditions for the specified location.
