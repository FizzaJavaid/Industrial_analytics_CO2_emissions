# Industrial Energy & CO₂ Emissions Prediction

📌 Project Overview
This project explores the relationship between industrial process variables and CO₂ emissions using fundamental data science techniques. The objective is to build predictive models that estimate emissions based on operational factors such as energy consumption, temperature and production output.
As a Chemical Engineering graduate transitioning into Data Science, this project reflects my ability to apply engineering intuition to data-driven problem solving.

🎯 Objectives
* Analyze how industrial variables influence CO₂ emissions
* Build and compare machine learning models
* Evaluate model performance using error metrics
* Demonstrate how data science can support sustainability

📊 Dataset
A small synthetic dataset was created for demonstration purposes, containing:
* Energy Consumption
* Temperature
* Production Output
* CO₂ Emissions
Note: This dataset is simplified and intended for learning. Future work will involve real-world, large-scale datasets.

🧠 Methodology
1. Data Preparation
* Created structured dataset using pandas
* Selected relevant features and target variable

2. Feature Selection
* Input Features (X):
  * Energy Consumption
  * Temperature
  * Production Output
* Target Variable (y):
  * CO₂ Emissions

3. Train-Test-Split
* Split dataset into training (80%) and testing (20%) sets
* Ensures unbiased model evaluation

4. Model Implementation
Two models were implemented and compared:
* Linear Regression
* Random Forest Regressor

5. Model Evaluation
* Used Mean Squared Error (MSE) to evaluate performance
* Compared prediction accuracy of both models

6. Data Visualization
* Pairplot used to explore relationships between variables

📈 Results & Insights
* A strong positive relationship exists between energy consumption, production output and CO₂ emissions
* Linear Regression performed well due to the linear nature of the dataset
* Random Forest captured patterns but did not significantly outperform due to small dataset size

🌍 Sustainability Relevance
This project demonstrates how data science can contribute to sustainability:
* Predict emissions based on industrial activity
* Help industries optimize energy usage
* Support decision-making for reducing carbon footprint
* Provide a foundation for climate-focused data analysis

🛠️ Tools & Technologies
* Python
* pandas
* matplotlib, seaborn
* scikit-learn

🚀 Future Work
* Apply the model to real-world industrial datasets
* Incorporate larger and more complex data
* Explore advanced models (XGBoost, Neural Networks)
* Perform deeper environmental impact analysis

👩‍💻 Author
Fizza Javaid
Chemical Engineer → Aspiring Data Scientist

💡 Key Takeaway
This project represents my transition from process-based engineering thinking to data-driven analysis, where I use machine learning to understand and predict real-world environmental challenges.
