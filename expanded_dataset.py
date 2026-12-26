import pandas as pd
from itertools import product

complaint_data = {
    'Road/Pothole': {
        'High': [
            "Deep pothole causing accidents",
            "Major road collapse blocking traffic",
            "Dangerous pothole near a school",
            "Severely damaged road causing injuries",
            "Large pothole on a busy highway"
        ],
        'Medium': [
            "Multiple potholes on the residential road",
            "Uneven road surface affecting vehicles",
            "Road requires resurfacing",
            "Damaged road causing inconvenience",
            "Potholes developing after rainfall"
        ],
        'Low': [
            "Minor cracks on the roadside",
            "Small pothole on an unused road",
            "Slight damage to the road surface",
            "Minor wear on the road surface",
            "Small crack near the footpath"
        ]
    },

    'Water Supply': {
        'High': [
            "Contaminated drinking water causing illness",
            "Major water pipeline burst flooding the road",
            "No drinking water available for three days",
            "Sewage mixed with the drinking water supply",
            "Complete water supply failure near a hospital"
        ],
        'Medium': [
            "Low water pressure in residential buildings",
            "Irregular water supply in the locality",
            "Water supply stops before the scheduled time",
            "Water pipeline leaking continuously",
            "Insufficient water supply during morning hours"
        ],
        'Low': [
            "Minor leakage from a public water tap",
            "Small amount of water dripping from a pipe",
            "Slight delay in scheduled water supply",
            "Minor leakage from a water pipe joint",
            "Small leak from a public water connection"
        ]
        },

    'Garbage/Sanitation': {
        'High': [
            "Hazardous medical waste dumped near houses",
            "Garbage blocking the main road",
            "Rotting waste causing serious health problems",
            "Garbage accumulation attracting disease carrying insects",
            "Toxic waste dumped near a public school"
        ],
        'Medium': [
            "Garbage bins overflowing in residential areas",
            "Waste collection vehicle has not arrived",
            "Foul smell from uncollected garbage",
            "People dumping household waste on an open plot",
            "Street sweeping is not happening regularly"
        ],
        'Low': [
            "Small plastic wrappers scattered near the footpath",
            "Minor accumulation of dry leaves",
            "Small amount of litter near a dustbin",
            "Slight delay in daily garbage collection",
            "Few empty plastic bottles near the roadside"
        ]
        },

    'Street Lights': {
        'High': [
            "Exposed electrical wires hanging from a street light pole",
            "Damaged street light pole about to collapse",
            "Entire main road is dark causing accidents",
            "Electrical sparks coming from a street light pole",
            "Street lights near the hospital have completely failed"
        ],
        'Medium': [
            "Street light is not working in our locality",
            "Several street lamps are not switching on",
            "Street light near the bus stop stopped working",
            "Street lamps switch off earlier than scheduled",
            "Street lights provide insufficient visibility at night"
        ],
        'Low': [
            "Street lamp flickering occasionally",
            "Street light brightness has slightly decreased",
            "Minor damage to the street lamp cover",
            "Street lamp switches on a few minutes late",
            "Dust accumulated on the street light cover"
        ]
        },

    'Drainage': {
        'High': [
            "Open manhole causing danger to pedestrians",
            "Sewage water entering residential houses",
            "Drainage chamber collapsed on a busy road",
            "Sewage overflowing into drinking water pipelines",
            "Broken manhole cover causing serious accidents"
        ],
        'Medium': [
            "Drainage water overflowing on the street",
            "Blocked sewage pipe causing foul smell",
            "Rainwater is not draining properly",
            "Blocked gutter outside a residential building",
            "Drainage system requires cleaning"
        ],
        'Low': [
            "Minor blockage in the drainage pipe",
            "Small amount of stagnant water near the drain",
            "Slight accumulation of waste near the drain",
            "Minor accumulation of leaves in the gutter",
            "Small amount of mud near the drainage outlet"
        ]
        },

    'Human Security': {
        'High': [
            "Physical assault reported in a public area",
            "Person facing immediate danger from domestic violence",
            "Missing child reported by family members",
            "Sexual assault incident reported by a citizen",
            "Person unconscious and requiring emergency assistance",
            "Human trafficking suspected in the locality",
            "Person receiving serious threats of violence",
            "Violent confrontation causing injuries",
            "Person being attacked in a public place",
            "Child facing immediate physical danger"
        ],
        'Medium': [
            "Suspicious activity observed near a residential building",
            "Citizen requesting a routine police patrol",
            "Residents requesting improved security arrangements",
            "Request for additional security personnel in a public area",
            "Citizen requesting information about local safety services"
        ]
    }
}

def generate_expanded_data():

    prefixes = [
        "",
        "I want to report that ",
        "A citizen reported that ",
        "Please look into this issue: "
    ]

    suffixes = [
        "",
        " in our locality.",
        " Please take necessary action."
    ]

    data = []

    for category, priorities in complaint_data.items():
        for priority, descriptions in priorities.items():
            for description in descriptions:
                for prefix, suffix in product(prefixes, suffixes):

                    text = (prefix + description + suffix).strip()

                    data.append({
                        'description': text,
                        'category': category,
                        'priority': priority,
                        'base_description': description
                    })

    return pd.DataFrame(data)


if __name__ == "__main__":

    df = generate_expanded_data()

    print("\nExpanded Dataset:")
    print(df.head())

    print("\nTotal Records:")
    print(len(df))

    print("\nUnique Descriptions:")
    print(df['description'].nunique())

    print("\nUnique Base Descriptions:")
    print(df['base_description'].nunique())

    print("\nCategory Distribution:")
    print(df['category'].value_counts())

    print("\nPriority Distribution:")
    print(df['priority'].value_counts())

    print("\nCategory-wise Priority Distribution:")
    print(pd.crosstab(df['category'], df['priority']))
    
