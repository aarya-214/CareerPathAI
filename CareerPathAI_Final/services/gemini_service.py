import os
import json
import re
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.environ.get("GEMINI_API_KEY", ""))

def load_trusted_resources():
    try:
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        resources_path = os.path.join(base_dir, 'data', 'resources.json')
        with open(resources_path, 'r') as f:
            return json.load(f)
    except Exception:
        return []

def generate_ai_recommendations(ml_context):
    if not os.environ.get("GEMINI_API_KEY"):
        return None

    trusted_resources = load_trusted_resources()

    prompt = f"""
    You are an expert Career Coach AI. You are provided with the following objective Machine Learning assessment of a student.
    
    Student Context:
    {json.dumps(ml_context, indent=2)}
    
    Trusted Resources Catalog (Use these for recommendations if they fit, DO NOT fabricate URLs):
    {json.dumps(trusted_resources, indent=2)}
    
    Based ONLY on these facts, provide a structured JSON response containing a personalized career strategy.
    The response MUST be valid JSON, strictly following this structure:
    {{
      "summary": "2-3 sentences of personalized career advice.",
      "priority_level": "Foundation Building" | "Career Growth" | "Career Ready / Advanced",
      "top_priorities": ["priority 1", "priority 2", "priority 3"],
      "skill_gaps": ["gap 1", "gap 2"],
      "courses": [
         {{ "title": "Course Name", "platform": "Platform", "skill": "Skill", "level": "Level", "cost": "Free/Paid", "certificate": true/false, "url": "URL" }}
      ],
      "certifications": [
         {{ "title": "Cert Name", "provider": "Provider", "level": "Level" }}
      ],
      "projects": [
         {{ "title": "Project Idea", "difficulty": "Level", "skills": ["Skill1", "Skill2"], "reason": "Why" }}
      ],
      "internship_strategy": ["strategy 1", "strategy 2"],
      "job_strategy": ["role 1", "role 2", "role 3"],
      "roadmap_30_days": [ {{"task": "...", "reason": "...", "effort": "...", "priority": "..."}} ],
      "roadmap_60_days": [ {{"task": "...", "reason": "...", "effort": "...", "priority": "..."}} ],
      "roadmap_90_days": [ {{"task": "...", "reason": "...", "effort": "...", "priority": "..."}} ],
      "extra_growth_actions": ["action 1", "action 2"]
    }}
    
    Rules:
    - Never contradict the ML result or score.
    - Only output valid JSON without markdown codeblocks or other text.
    - Tailor the advice precisely to their domain ({ml_context.get('domain')}) and current readiness.
    - If score < 65, focus on foundation. If 65-84.99, focus on growth. If 85+, focus on advanced differentiation.
    - DO NOT invent random URLs. If you recommend a specific course, use the URL from the Trusted Resources Catalog, or a generic URL like "https://www.coursera.org" if not in the catalog.
    """

    try:
        model = genai.GenerativeModel(
            "gemini-1.5-flash",
            generation_config={"response_mime_type": "application/json"}
        )
        response = model.generate_content(prompt)
        text_response = response.text
        
        # Clean up markdown if Gemini still injects it despite mime_type
        match = re.search(r"```(?:json)?(.*?)```", text_response, re.DOTALL)
        if match:
            text_response = match.group(1)
            
        return json.loads(text_response.strip())
    except Exception as e:
        print(f"Gemini API Error (Recommendations): {e}")
        return None

def chat_with_coach(ml_context, user_message, chat_history=None):
    if not os.environ.get("GEMINI_API_KEY"):
        return "The AI Coach is currently unavailable."
        
    system_instruction = f"""
    You are an expert Career Coach AI representing 'CareerPath AI'. You are advising a student.
    Here is their profile and ML analysis:
    {json.dumps(ml_context, indent=2)}
    
    INSTRUCTIONS:
    - Answer their questions in a helpful, specific, and actionable way.
    - Personalize your advice based on their profile data (strengths, skill gaps, readiness score, domain).
    - If they ask general career questions, answer naturally based on industry standards.
    - Format your response cleanly using paragraphs, bullet points, or numbered lists.
    - DO NOT invent personal information they haven't provided.
    - Be conversational, professional, and encouraging.
    """
    
    try:
        model = genai.GenerativeModel("gemini-1.5-flash")
        
        messages = []
        # Inject system instruction as a conversation context since old SDK doesn't support system_instruction arg
        messages.append({"role": "user", "parts": [system_instruction]})
        messages.append({"role": "model", "parts": ["Understood. I am your CareerPath AI Coach. How can I help you today?"]})
        
        if chat_history:
            # chat_history has [{"role": "user", "parts": [{"text": "..."}]}] from frontend
            # We need to ensure it matches the expected structure.
            for msg in chat_history:
                text = msg["parts"][0]["text"] if isinstance(msg["parts"][0], dict) else msg["parts"][0]
                messages.append({"role": msg["role"], "parts": [text]})
                
        messages.append({"role": "user", "parts": [user_message]})
        
        response = model.generate_content(messages)
        return response.text
    except Exception as e:
        print(f"Gemini API Error (Chat): {e}")
        raise e
