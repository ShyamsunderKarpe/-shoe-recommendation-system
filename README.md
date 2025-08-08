Shoe Recommendation System - AnalogDots Assessment
1. Recommendation Algorithm and Rationale
This project implements a content-based filtering approach for recommending shoes to users. The algorithm compares user preferences with product features such as brand, type, material, and color. By computing similarity scores between user profiles and shoes in the catalog, the system recommends items that closely match a user’s style and preferences.

Why content-based filtering?
This approach is chosen because it works well even when user interaction data is limited, and it does not suffer from cold-start problems as severely as collaborative filtering.
2. Personalized Service Logic
Two personalized service features are designed to enhance user engagement:

a. Shoe Replacement Suggestion
Based on a user’s wear frequency and purchase history, the system can suggest when to replace old shoes. If a user wears a particular pair more than a threshold (e.g., 150 times), the system triggers a replacement suggestion.
Pseudocode:
If wear_count_of_shoe > 150:
    Notify user: "Consider replacing your [shoe_name]. It has been worn extensively.

b. Shoe Care Notifications
The system tracks shoe care activity using device data. If a shoe hasn't been cared for after 30 uses, it notifies the user. 
Pseudocode:
If care_count == 0 and wear_count > 30:
    Notify user: "Your [shoe_name] may need cleaning. Consider using the care device.
Why include personalized logic?
These services improve the customer experience and help increase the lifetime value of both shoes and the customer by offering timely, relevant advice

3. How to Set Up and Run the Project
Requirements
Python 3.x
Packages: pandas, numpy, scikit-learn
Installation Steps
1.Clone the repository: 
git clone https://github.com/yourusername/AnalogDots_Recommendation.git
cd AnalogDots_Recommendation
2.Create and activate a virtual environment: 
python -m venv shoe_recommend
shoe_recommend\Scripts\activate  # for Windows
3.Install dependencies:
pip install -r requirements.txt
4.Run the recommendation system:
cd recommendation_system
python recommender.py
4. Database Schema Design
The database is designed using PostgreSQL and includes the following tables:
users: Contains user demographics (id, name, age, gender, etc.)
shoes: Contains detailed shoe attributes (brand, type, material, color, etc.)
interactions: Tracks user actions like views, purchases, and wishlist adds.
care_history: Records usage of shoe-care devices (shoe_id, care_mode, date).
recommendations: Logs recommended shoes per user (optional, for A/B testing).
Why this schema?
The schema ensures data integrity, supports analytics, and is optimized for storing interaction patterns and recommendation outputs efficiently.

5. Synthetic Dataset Description
Synthetic data was created to simulate real-world user behavior:

sample_user_profiles.csv: Contains mock user data (age, gender, preferences, etc.)

sample_shoe_catalog.csv: Contains shoe attributes like brand, material, type, and color.

sample_user_interactions.csv: Simulates user activity like views, purchases, and wishlist adds.

Why synthetic data?
This allows testing the full system without needing real customer data, ensuring privacy and faster iteration.

6. Project Folder Structure
AnalogDots_Recommendation/
├── data/
│   ├── sample_user_profiles.csv
│   ├── sample_shoe_catalog.csv
│   └── sample_user_interactions.csv
├── recommendation_system/
│   ├── recommender.py
│   └── personalized_services.py
├── schema.sql
├── requirements.txt
└── README.md




