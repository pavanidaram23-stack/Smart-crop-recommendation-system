import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier
import pickle
import os

# Find project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Dataset path
data_path = os.path.join(BASE_DIR, "crop_data.csv")

# Load dataset
data = pd.read_csv(data_path)

# Encoders
le_district = LabelEncoder()
le_soil = LabelEncoder()
le_season = LabelEncoder()
le_water = LabelEncoder()
le_crop = LabelEncoder()

data["District"] = le_district.fit_transform(data["District"])
data["Soil"] = le_soil.fit_transform(data["Soil"])
data["Season"] = le_season.fit_transform(data["Season"])
data["Water"] = le_water.fit_transform(data["Water"])
data["Crop"] = le_crop.fit_transform(data["Crop"])

# Features
X = data[["District","Soil","Season","Water"]]
y = data["Crop"]

# Train model
model = DecisionTreeClassifier()
model.fit(X, y)

# Save model
pickle.dump(model, open("model/model.pkl","wb"))
pickle.dump(le_district, open("model/le_district.pkl","wb"))
pickle.dump(le_soil, open("model/le_soil.pkl","wb"))
pickle.dump(le_season, open("model/le_season.pkl","wb"))
pickle.dump(le_water, open("model/le_water.pkl","wb"))
pickle.dump(le_crop, open("model/le_crop.pkl","wb"))

print("✅ Model trained successfully!")