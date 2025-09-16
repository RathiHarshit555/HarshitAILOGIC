#logic.py
import json

# --- Step 1: Load Internship Dataset ---
def load_dataset(filepath="data.json"):
    with open(filepath, "r") as f:
        return json.load(f)

# --- Step 2: Recommendation Function ---
def recommend_internships(user_input, dataset, top_n=5):
    recommendations = []

    for internship in dataset:
        score = 0

        # Match skills
        for skill in user_input["skills"]:
            if skill.lower() in [s.lower() for s in internship["skills_required"]]:
                score += 2

        # Match location
        if user_input["location"].lower() == internship["location"].lower():
            score += 1

        # Match interests/sector
        if user_input["interest"].lower() in internship["sector"].lower():
            score += 2

        if score > 0:
            recommendations.append((internship, score))

    # Sort by score (highest first)
    recommendations.sort(key=lambda x: x[1], reverse=True)

    # Return top N internships
    return [rec[0] for rec in recommendations[:top_n]]

# --- Step 3: Test the Function ---
if __name__ == "__main__":
    # Example user input
    user_input = {
        "education": "B.Tech CSE",
        "skills": ["Python", "Data Analysis"],
        "interest": "AI",
        "location": "Delhi"
    }

    dataset = load_dataset("data.json")
    results = recommend_internships(user_input, dataset)

    print("Recommended Internships:\n")
    for i, r in enumerate(results, 1):
        print(f"{i}. {r['title']} - {r['location']}")
        print(f"   Sector: {r['sector']}")
        print(f"   Skills Required: {', '.join(r['skills_required'])}")
        print(f"   Description: {r['description']}\n")
