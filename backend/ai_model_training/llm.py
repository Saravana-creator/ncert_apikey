import re
import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
script_dir = os.path.dirname(os.path.abspath(__file__))
env_path = os.path.join(script_dir, "gemini.env")
load_dotenv(env_path)

# Robust API Key Discovery
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")

def get_working_model():
    if not GEMINI_API_KEY:
        print("[ERROR] Gemini API key not found in .env")
        return None
    
    try:
        genai.configure(api_key=GEMINI_API_KEY, transport='rest')
        
        # Performance discovery: find first functional model
        for m in genai.list_models():
            if "generateContent" in m.supported_generation_methods:
                print(f"Using Gemini model: {m.name}")
                return genai.GenerativeModel(m.name)
    except Exception as e:
        print(f"[ERROR] Model discovery failed: {e}")
    return None

model = get_working_model()
model_loaded = model is not None

if not model_loaded:
    print("[WARNING] Could not load any valid Gemini models. Falling back to basic logic.")


def answer(question, context_items):
    """
    Generate accurate answer using RAG context with Chain-of-Thought.
    """
    if not context_items:
        return {
            "answer": "I don't have enough specific information in the uploaded NCERT chapters to answer this accurately. Please upload the relevant chapter pages.",
            "citations": []
        }
    
    # Check for direct math calculation first to avoid model confusion
    math_result = handle_math_question(question)
    if math_result:
        return {"answer": math_result, "citations": ["Calculator Tool"]}

    context_text = ""
    citations = []
    seen = set()
    
    for i, item in enumerate(context_items):
        source = f"{item['source']} (Page {item['page']})"
        context_text += f"Source [{i+1}] (from {source}):\n{item['text']}\n\n"
        if source not in seen:
            citations.append(source)
            seen.add(source)

    if model_loaded and model:
        try:
            # Enhanced prompt with Step-by-Step reasoning (Chain of Thought)
            full_prompt = f"""You are a precise NCERT Subject Matter Expert. Your goal is to provide ACCURATE answers based ONLY on the provided context.

RULES:
1. If the info is NOT in the context, clearly state: "The provided materials do not contain this information."
2. Be extremely careful with chronology (before/after/first/last).
3. Ignore irrelevant context (e.g., ignore Math formulas if the question is about History).
4. Use a TWO-STEP process: 
   - Step 1: Extract direct evidence from the sources.
   - Step 2: Formulate the final answer based on that evidence.

Context:
{context_text[:5000]}

Question: {question}

Please answer in this format:
- Reasoning: (Briefly explain your logic using step 1)
- Answer: (The final classroom-ready answer)
"""
            
            response = model.generate_content(full_prompt)
            answer_text = response.text.strip()
            
            return {
                "answer": answer_text,
                "citations": citations
            }
                
        except Exception as e:
            print(f"[ERROR] Gemini Generation error: {e}")
            return generate_structured_answer(question, context_items)
    else:
        return generate_structured_answer(question, context_items)

def handle_math_question(question):
    """Handle basic math to prevent LLM hallucinations on numbers"""
    q = question.lower()
    # Simple regex for 'convert X m to km' or '2500m to km'
    match = re.search(r'(\d+)\s*(m|meter|meters)\s*(in|to|as)\s*(km|kilometer|kilometers)', q)
    if match:
        val = float(match.group(1))
        return f"**Answer:** {val} meters is equal to **{val/1000} kilometers** (1 km = 1000 m)."
    return None

def generate_structured_answer(question, context_items):
    """Fallback: Return most relevant chunk directly"""
    best = context_items[0]
    return {
        "answer": f"**Evidence found in book:**\n{best['text']}\n\n*(Model offline - showing direct source)*",
        "citations": [f"{best['source']} (Page {best['page']})"]
    }