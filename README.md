🍽️ Restaurant Recommender (Web UI)

This is a Streamlit web application that provides content-based restaurant recommendations using food reviews.
It helps you find restaurants based on your food cravings or find restaurants similar to ones you already like.

Features

    Search by keywords or dishes (e.g., "biriyani, spicy chicken, burger").

    Get restaurants similar to a restaurant you already like.

    Filter by city, minimum average rating, and minimum number of reviews.

    Works with the bundled dataset or any .xlsx you upload.

    Fully component-based, making it easy to extend and maintain.

Quickstart (Windows & Ubuntu)

    1️⃣ Clone the repository

        git clone https://github.com/MezbahUddin21/restaurant-recommender.git
        cd restaurant-recommender

    2️⃣ Create a virtual environment

        Ubuntu / MacOS / Linux

            python3 -m venv .venv
            source .venv/bin/activate


        Windows (PowerShell)

            python -m venv .venv
            .\.venv\Scripts\Activate.ps1


        If venv is not available on Ubuntu/Debian, install it first:

        sudo apt install python3-venv

    3️⃣ Install dependencies

        pip install -r requirements.txt

        If you don’t have requirements.txt, install manually:

        pip install streamlit pandas numpy scikit-learn openpyxl

    4️⃣ Run the app

        streamlit run app.py

        The app will open in your default browser at:

        http://localhost:8501

Dataset

    By default, the app looks for:

    Food Review Dataset of Bangladesh.xlsx

    in the project folder.

    Alternatively, you can set an environment variable to use a different file:

    export DATA="/path/to/your/dataset.xlsx"  # Linux/Mac
    setx DATA "C:\path\to\your\dataset.xlsx"  # Windows


    Or upload a dataset directly via the app UI.

Dataset requirements

    Must have a restaurant column (name of the restaurant).

    Optional city column (defaults to Unknown).

    One text column containing reviews (text, review_text, or preprocessed_text).

    Optional rating column (rating, ratings, stars, or ratings_int).

How It Works

    Aggregates all reviews per (restaurant, city).

    Builds a TF-IDF model over the aggregated text.

    Calculates cosine similarity between your query or a restaurant’s text and all restaurant texts.

    Returns the top restaurants based on similarity score.

    The “score” column in the results shows how similar the restaurant is to your query.

Customization

    You can adapt build_vectorizer and the recommendation functions to use your own vectorizer or embeddings.

    Fully component-based architecture: data loader, vectorizer, filters, recommender, and UI are all modular and reusable.


Author

    Developed by Mezbah Uddin Maruf for ML experimentation and portfolio projects.

