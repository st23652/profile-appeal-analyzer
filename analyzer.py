import random
import json
import os

def load_config(filename="config.json"):
    """
    Loads configuration data (links, targets) from a JSON file.
    This is the automation step that removes hardcoded values.
    """
    try:
        # Get the directory of the current script and join it with the filename
        script_dir = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(script_dir, filename)
        
        with open(file_path, 'r') as f:
            config_data = json.load(f)
        return config_data
    except FileNotFoundError:
        print(f"ERROR: Configuration file '{filename}' not found. Please create it first.")
        return None
    except json.JSONDecodeError:
        print(f"ERROR: Could not decode JSON from '{filename}'. Check file format.")
        return None

def analyze_professional_appeal(links, target_scores, simulation_range):
    """
    Analyzes professional appeal based on simulated scores using configuration data.
    """

    print("--- Running Automated Appeal Analysis ---")
    
    # Print the links being analyzed (using the loaded config data)
    for platform, link in links.items():
        print(f"Analyzing {platform}: {link}")
    print("\n")

    # --- 1. Simulate Current Scores (Using the simulation range from config) ---
    min_score = simulation_range.get('min', 50)
    max_score = simulation_range.get('max', 100)
    
    current_scores = {
        'GitHub': random.randint(min_score, max_score),
        'Portfolio': random.randint(min_score, max_score),
        'LinkedIn': random.randint(min_score, max_score)
    }

    # --- 2. Generate Platform-Specific Feedback ---
    # This logic remains the core of the analysis, using the target scores from the config
    feedback_report = {
        'GitHub': [],
        'Portfolio': [],
        'LinkedIn': [],
        'Overall_Brand': []
    }

    # Helper function to generate feedback based on platform
    def generate_feedback(platform, score, target, thresholds):
        feedback_report[platform].append(f"Current {platform} Score: {score}/{target}")
        if score < thresholds[0]:
            feedback_report[platform].append(f"⚠️ **IMPROVE:** Your {platform} presence needs significant work. Action: {thresholds[3]}")
        elif score < thresholds[1]:
            feedback_report[platform].append(f"✅ **FOCUS:** Your {platform} is solid. Enhance it by: {thresholds[4]}")
        else:
            feedback_report[platform].append(f"⭐️ **EXCELLENT:** Your {platform} profile is strong. Focus on: {thresholds[5]}")

    # Define thresholds and specific advice (customize these)
    feedback_criteria = {
        'GitHub': [65, 80, 
                   "project READMEs and commit consistency.", 
                   "ensuring your pinned repositories showcase your best work and adding unit tests.", 
                   "actively contributing and exploring open-source work."],
        'Portfolio': [70, 85, 
                      "mobile-responsiveness, speed, and a clear 'About Me' section.", 
                      "adding a 'Lessons Learned' section to each project and professional screenshots.", 
                      "adding a case study or technical blog posts."],
        'LinkedIn': [60, 75, 
                     "a professional photo, a compelling Headline, and detailed Experience sections.", 
                     "adding rich media to experience entries and seeking more skill endorsements.", 
                     "engaging with industry posts and connecting with key professionals."]
    }

    # Run feedback generation for each platform
    for platform in ['GitHub', 'Portfolio', 'LinkedIn']:
        score = current_scores[platform]
        target = target_scores.get(platform, 85) # Use 85 as a default if target is missing
        criteria = feedback_criteria[platform]
        generate_feedback(platform, score, target, criteria)


    # --- 3. Generate Overall Brand and Appeal Feedback ---
    avg_score = sum(current_scores.values()) / len(current_scores)
    feedback_report['Overall_Brand'].append(f"**Combined Appeal Score: {avg_score:.2f}/100**")

    if avg_score < 70:
        feedback_report['Overall_Brand'].append("🚨 **ACTION REQUIRED:** Your overall professional appeal is inconsistent. Prioritize improving the weakest link first.")
    elif avg_score < 85:
        feedback_report['Overall_Brand'].append("📈 **GOOD PROGRESS:** Your appeal is strong. Ensure your **'story' or 'niche'** is consistent across all three platforms.")
    else:
        feedback_report['Overall_Brand'].append("🚀 **OUTSTANDING BRAND:** You have a very compelling professional brand. Focus now on **visibility and networking**.")

    return feedback_report

def format_report(report):
    """Formats the feedback report for clean console output."""
    print("\n" + "="*50)
    print("        PROFESSIONAL APPEAL ANALYSIS REPORT")
    print("="*50 + "\n")

    for section, feedback in report.items():
        if section == 'Overall_Brand':
            print("\n" + "#"*15 + " OVERALL BRAND & APPEAL " + "#"*15)
        else:
            print(f"\n--- {section.upper()} ANALYSIS ---")

        for item in feedback:
            print(f"- {item}")
    
    print("\n" + "="*50)


# --- Automated Execution ---
if __name__ == "__main__":
    config = load_config()
    
    if config:
        # Automatically pull data from the loaded configuration
        links = config.get('profile_links', {})
        target_scores = config.get('target_scores', {})
        simulation_range = config.get('simulation_range', {})

        if links and target_scores:
            analysis_results = analyze_professional_appeal(links, target_scores, simulation_range)
            format_report(analysis_results)
        else:
            print("ERROR: Configuration is missing 'profile_links' or 'target_scores'.")