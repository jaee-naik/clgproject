import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
import pickle
import os

def generate_synthetic_data(n_samples):
    categories = ['Road/Pothole', 'Water Supply', 'Garbage/Sanitation', 'Street Lights', 'Drainage', 'Human Security']
    
    data = []
    for _ in range(n_samples):
        cat = np.random.choice(categories)
        if cat == 'Road/Pothole':
            desc = np.random.choice([
                      "Huge pothole on the main road causing traffic.",
    "Road is completely broken after the rains.",
    "Very deep pothole near the intersection.",
    "The street has not been repaired, multiple potholes.",
    "Large pothole causing difficulty for vehicles.",
    "Deep pothole creating a serious road safety hazard.",
    "Multiple potholes reported along the main road.",
    "Damaged road surface causing traffic congestion.",
    "Road has cracks and uneven surfaces after heavy rain.",
    "Potholes near a school or busy pedestrian area.",
    "Broken road causing vehicles to slow down suddenly.",
    "Severely damaged section of road requires urgent repair.",
    "Minor cracks on the roadside.",
    "Small pothole on an unused road.",
    "Slight damage to the road surface."

            ])
            if any(keyword in desc.lower() for keyword in ['huge', 'deep', 'serious', 'school', 'urgent', 'traffic']):
                priority = 'High'
            elif any(keyword in desc.lower() for keyword in ['minor', 'small', 'slight']):
                priority = 'Low'
            else:
                priority = 'Medium'

        elif cat == 'Water Supply':
            desc = np.random.choice([
                "No water supply since 3 days.",
                "Dirty water coming from the taps.",
                "Low pressure in water supply line.",
                "Pipeline broken and water is leaking.",
                "Minor leakage from a public water tap.",
                "Slight delay in regular water supply.",
                "Small leak in a water pipe.",
                "Contaminated drinking water supplied to houses.",
                "Major water pipeline burst on the main road.",
                "No drinking water available in the entire area.",
                "Irregular water supply in our locality.",
                "Water pressure decreases during the evening.",
                "Water supply stops earlier than scheduled.",
                "Minor dripping from a public water tap.",
                "Small amount of water leaking from a pipe joint."
            ])
            if any(keyword in desc.lower() for keyword in ['no water', 'broken', 'dirty water', 'contaminated', 'burst', 'no drinking water']):
                priority = 'High'
            elif any(keyword in desc.lower() for keyword in ['minor', 'slight', 'small']):
                priority = 'Low'
            else:
                priority = 'Medium'

        elif cat == 'Garbage/Sanitation':
            desc = np.random.choice([
                "Garbage has not been collected for a week.",
                "People are dumping trash on the open plot.",
                "Foul smell from the uncollected garbage bin.",
                "Street sweeping is not happening regularly.",
                  "Small amount of litter near the footpath.",
                "Minor garbage scattered near the dustbin.",
                "Slight delay in daily garbage collection.",
                "Garbage blocking the main road.",
                "Hazardous waste dumped near a school.",
                 "Medical waste dumped in a public area.",
                "Rotting garbage attracting rats and insects.",
                "Garbage bins overflowing in the residential area.",
                "Waste collection vehicle has not arrived today.",
                "Small plastic wrappers scattered on the street.",
                "Minor accumulation of dry leaves near the footpath."
            ])
            if any(keyword in desc.lower() for keyword in ['week', 'blocking', 'hazardous', 'medical waste', 'rats and insects']):
                priority = 'High'
            elif any(keyword in desc.lower() for keyword in ['small', 'minor', 'slight']):
                priority = 'Low'
            else:
                priority = 'Medium'


        elif cat == 'Street Lights':
            desc = np.random.choice([
                "Street light is not working in our lane.",
                "The entire street is dark, causing safety issues.",
                "Pole light flickering continuously.",
                "Street lights near the hospital are not working.",
                "All lights on the main road are switched off.",
                "Exposed electrical wires on a street light pole.",
                "Damaged street light pole may fall on pedestrians.",
                "Street lamp stopped working yesterday.",
                "Street light is not functioning near our house.",
                "One street lamp is not switching on.",
                "Street light flickering intermittently.",
                "Street lamp flickering during the evening.",
                "Exposed electrical wires hanging from a lamp post.",
                "Street lamp not working near the bus stop.",
                "Street light flickering occasionally at night."
            ])
            if any(keyword in desc.lower() for keyword in ['safety', 'entire street', 'hospital', 'all lights', 'exposed electrical wires', 'may fall']):
                priority = 'High'
            elif 'flickering' in desc.lower():
                priority = 'Low'
            else:
                priority = 'Medium'


        elif cat == 'Drainage':
            desc = np.random.choice([
                "Open manhole in the middle of the road.",
                "Drainage water overflowing on the street.",
                "Sewage line blocked and smelling bad.",
                "Minor blockage in the drainage pipe.",
                "Small amount of stagnant water near the drain.",
                "Slight accumulation of waste near the drain.",
                "Sewage water entering residential houses.",
                "Broken manhole cover near a school.",
                "Sewage overflowing into drinking water supply.",
                "Deep open drain causing danger to pedestrians.",
                "Drainage chamber collapsed on the main road.",
                "Rainwater is not draining properly.",
                "Blocked gutter outside our building.",
                "Minor accumulation of leaves in the drain.",
                "Small amount of mud near the drainage outlet."
            ])
            if any(keyword in desc.lower() for keyword in ['open manhole', 'entering residential', 'broken manhole', 'drinking water', 'danger', 'collapsed']):
                priority = 'High'
            elif any(keyword in desc.lower() for keyword in ['minor', 'small', 'slight']):
                priority = 'Low'
            else:
                priority = 'Medium'

        elif cat == 'Human Security':
            desc = np.random.choice([
                "Rape or sexual assault incident reported.",
                "Person facing harassment in a public area.",
                "Physical assault or violent behavior reported.",
                "Missing person reported by family members.",
                "Person injured or in immediate danger.",
                "Suspicious activity reported in a public place.",
                "Child or vulnerable person requiring assistance.",
                "Domestic violence incident reported.",
                "Person being threatened or intimidated.",
                "Human trafficking or exploitation suspected.",
                "Person unconscious or requiring emergency help.",
                "Public fight or violent confrontation reported.",
                "Person being followed and threatened in a public place.",
                "Suspicious activity observed near a residential building.",
                "Citizen requesting a routine police patrol in the locality."
            ])

            priority = 'High' if any(keyword in desc.lower() for keyword in ['rape', 'sexual assault', 'assault', 'injured', 'immediate danger', 'violence', 'trafficking', 'unconscious', 'threatened', 'missing person', 'harassment', 'emergency', 'fight', 'vulnerable person', 'violent']) else 'Medium'

        data.append({'description': desc, 'category': cat, 'priority': priority})
    
    return pd.DataFrame(data)

if __name__ == "__main__":
    df = generate_synthetic_data(500)

    print(df)

    print("\nCategory Distribution:")
    print(df['category'].value_counts())

    print("\nPriority Distribution:")
    print(df['priority'].value_counts())

    print("\nCategory-wise Priority Distribution:")
    print(pd.crosstab(df['category'], df['priority']))