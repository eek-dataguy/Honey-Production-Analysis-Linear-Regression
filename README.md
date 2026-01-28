# 🍯 Honey Production Analysis (Linear Regression)

## Project Overview
This project analyzes historical honey production data in the United States to understand long-term trends and predict future production levels. Using **linear regression**, we model how total honey production has changed over time and estimate what production may look like in the year **2050**.

The goal is to demonstrate how data cleaning, aggregation, visualization, and machine learning can be combined to generate real-world insights from messy datasets.

---

## Dataset
The dataset was sourced from Kaggle and contains honey production data across U.S. states and years.

### Columns
- `state` – U.S. state
- `numcol` – Number of honey-producing colonies
- `yieldpercol` – Yield per colony
- `totalprod` – Total honey production
- `stocks` – Honey stocks
- `priceperlb` – Price per pound
- `prodvalue` – Total production value
- `year` – Year of record

---

## Objectives
1. Aggregate total honey production by year  
2. Visualize production trends over time  
3. Build a linear regression model  
4. Predict future honey production through 2050  

---

## Technologies Used
- **Python**
- **Pandas** – data manipulation and aggregation
- **NumPy** – numerical operations
- **Matplotlib** – data visualization
- **Scikit-learn** – linear regression modeling

---

## Methodology

### 1. Data Inspection
- Reviewed dataset structure using `.head()`
- Identified relevant variables for analysis

### 2. Data Aggregation
- Grouped data by `year`
- Calculated mean total production per year

### 3. Visualization
- Created a scatterplot of honey production vs. year
- Observed a downward (approximately linear) trend

### 4. Linear Regression
- Trained a `LinearRegression` model
- Extracted slope and intercept
- Plotted the regression line over historical data

### 5. Future Prediction
- Generated future years from 2013–2050
- Predicted honey production for each future year
- Visualized projected decline through 2050

---

## Results
- The regression model shows a **negative slope**, indicating a long-term decline in honey production.
- According to the model, honey production in **2050** is predicted to be significantly lower than historical averages.
- This model captures trend behavior, not causal ecological factors.

---

## Example Output
- Scatterplot of historical honey production
- Regression line fitted to historical data
- Line plot of predicted honey production through 2050

---

## Limitations
- Linear regression assumes a straight-line relationship
- Does not account for:
  - Environmental changes
  - Policy interventions
  - Technological advancements
- Predictions should be interpreted as **trend-based**, not definitive forecasts

---

## Future Improvements
- Try polynomial or exponential regression
- Add confidence intervals
- Normalize production per colony
- Incorporate additional explanatory variables

---

## Conclusion
This project demonstrates how simple machine learning models can be used to analyze historical trends and make future predictions. It highlights the power of Python and data science tools in transforming raw datasets into actionable insights.

---

## Author
**E EK - Data Scientist**  
Built as part of a data science learning project
