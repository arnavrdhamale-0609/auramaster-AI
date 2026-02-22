import os

class AuraMasterAI:
    def __init__(self, name, age, gender):
        self.name = name
        self.gender = gender.lower()
        self.age_cat = "Young" if age < 26 else "Middle-Aged" if age < 51 else "Old"
        
    def get_indian_season(self):
        # Current Date: Feb 2026
        return "Transitional Spring (Vasant)"

    def get_perfect_fit(self, occasion, preference, aesthetic):
        season = self.get_indian_season()
        
        # Example Logic for "Old + Maximalist + Saggy" in Winter/Spring
        if self.age_cat == "Old" and preference == "saggy" and aesthetic == "maximalist":
            clothing = "Oversized Silk Kaftan with heavy gold Zari work over Wide-leg Velvet Palazzo pants."
            makeup = "Bold Plum lip with a soft metallic chrome eyeshadow." if self.gender == "female" else "N/A"
            shoes = "Embellished Mojaris or textured refined loafers."
            accessories = "Jumbo oversized bangles and a statement silver choker."
        
        # Logic for "Young + Minimalist + Tight"
        elif self.age_cat == "Young" and preference == "tight":
            clothing = "Ribbed mock-neck crop top with high-waist tech-denim skinny jeans."
            makeup = "Blurred 'just-bitten' lip tint and graphic mocha-brown liner." if self.gender == "female" else "N/A"
            shoes = "Y2K-inspired platform footwear."
            accessories = "Small tinted geometric sunglasses."
            
        else:
            clothing = "Contemporary Straight Kurta with tailored trousers."
            makeup = "Dewy skin finish with a rosewood monochrome tint." if self.gender == "female" else "N/A"
            shoes = "White sneakers or chunky sandals."
            accessories = "Pilot double-bridge aviators."

        return {
            "Outfit": clothing,
            "Makeup/Grooming": makeup,
            "Footwear": shoes,
            "Accessories": accessories,
            "Season Context": f"Perfect for {season} day-to-night temperature swings."
        }

# --- TEST CASE: Old Maximalist ---
ai = AuraMasterAI("Rahul", 65, "Female")
verdict = ai.get_perfect_fit("Wedding", "saggy", "maximalist")

print(f"--- 🤖 AI VERDICT FOR {ai.age_cat} {ai.gender.upper()} ---")
for key, value in verdict.items():
    print(f"**{key}:** {value}")