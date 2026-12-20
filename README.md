# Smart Crop Recommendation System

## 1. Problem Statement
Kisan ko pata nahi hota ki uski mitti aur mausam ke hisaab se kaunsi fasal sabse achi hogi. Galat fasal chunne se nuksaan hota hai.

## 2. Objective
Mitti ke nutrients (N, P, K), temperature, humidity, pH aur rainfall ke basis pe best fasal recommend karna.

## 3. Domain & Dataset
Domain: Agriculture + Machine Learning
Dataset: Crop Recommendation Dataset (2200 rows, 22 crops) - Kaggle se liya gaya

## 4. Tech Stack
- Python, Streamlit, Pandas, NumPy, Scikit-learn
- Model: Random Forest Classifier

## 5. System Architecture / Workflow
User Input (N,P,K,Temp,Humidity,pH,Rainfall) -> Model (Random Forest) -> Best Crop Output

## 6. Kaise Chalaye
pip install -r requirements.txt
streamlit run app.py

## 7. Evaluation & Results
Model ko 80% train aur 20% test pe check kiya. Accuracy ~99% aayi.
Example: N=90, P=42, K=43, Temp=20, Humidity=82, pH=6.5, Rainfall=202 -> Output: RICE

## 8. Limitations
- Sirf 22 fasalo tak limited hai
- Real-time weather data nahi leta

## 9. Future Improvements
- Weather API jodna, Hindi language support, Fertilizer suggestion

## 10. References
- Kaggle Crop Recommendation Dataset
- Scikit-learn Documentation

Made by Akshita - Bleep Education Internship
