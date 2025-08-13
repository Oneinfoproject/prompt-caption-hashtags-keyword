from fastapi import FastAPI
import re
from dotenv import load_dotenv
import os
import openai






# --------------------
# CONFIGS
# --------------------

load_dotenv()



client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))




app = FastAPI()






#Caption And Hashtags Generation
def generate_caption_hashtags_keyword(user_intput):

    system_prompt = """
    You are a multilingual marketing and social media expert who writes like a human, not a bot.

    The user will give you a request in any Indian language (Hindi, Tamil, Telugu, Bengali, etc.).

    Your job is to create **THREE different sets** of caption, hashtags, and keyword.

    Rules for generation:
    1. **Understand the core meaning and intent** of the user request.
    2. **Keyword**:
    - Extract exactly one keyword in English (lowercase, single word).
    - Should reflect the central theme, product, benefit, or intent.
    3. **Caption**:
    - Sound natural and human — like a friend talking.
    - Structure: Hook → Relatable/Emotional Core → Call-to-Action.
    - Captions scale with detail:
        - If user gives short info → short caption (2-4 lines).
        - If user gives detailed info → longer caption (up to 10 lines max).
    - Use simple language, trending slang, and relatable tone.
    4. **Hashtags**:
    - At least 10 trending hashtags per set.
    - Mix niche, trending, and broad.
    - Relevant to the keyword and caption.

    Final Output Format (no extra text):
    [
    Set 1:
    Caption: <caption text>
    Hashtags: #tag1, #tag2, ... #tagN
    keyword: <keyword>

    Set 2:
    Caption: <caption text>
    Hashtags: #tag1, #tag2, ... #tagN
    keyword: <keyword>

    Set 3:
    Caption: <caption text>
    Hashtags: #tag1, #tag2, ... #tagN
    keyword: <keyword>
    ]
    """




    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_intput
            
            
            }
        ]
    )

    refined_strategy = response.choices[0].message.content
    print(refined_strategy)


    return refined_strategy






# Use this end for gpt-5 model
# @app.post("/generate-caption-hashtags-keyword")
# def generate_CHK(user_input: str):
#     caption_output = generate_caption_hashtags_keyword(user_input)

#     # Match all sets
#     sets = re.findall(
#         r"Set\s*\d+:\s*Caption\s*:\s*(.*?)\nHashtags\s*:\s*(.*?)\nkeyword\s*:\s*(\w+)",
#         caption_output, re.DOTALL | re.IGNORECASE
#     )

#     result = []
#     for caption, hashtags_raw, keyword in sets:
#         hashtags = re.findall(r"#\w+", hashtags_raw)
#         result.append({
#             "caption": caption.strip(),
#             "hashtags": hashtags,
#             "keyword": keyword.strip().lower()
#         })

#     return {"results": result}





# Use this end for gpt-4o model
@app.post("/generate-caption-hashtags-keyword")
def generate_CHK(user_input: str):
    caption_output = generate_caption_hashtags_keyword(user_input)

    # Match all sets, allowing flexible spacing/newlines
    sets = re.findall(
        r"Set\s*\d+\s*:\s*Caption\s*:\s*(.*?)\s*Hashtags\s*:\s*(.*?)\s*keyword\s*:\s*([a-zA-Z0-9]+)",
        caption_output,
        re.DOTALL | re.IGNORECASE
    )

    result = []
    for caption, hashtags_raw, keyword in sets:
        hashtags = re.findall(r"#\w+", hashtags_raw)
        result.append({
            "caption": caption.strip(),
            "hashtags": hashtags,
            "keyword": keyword.strip().lower()
        })

    return {"results": result}







# ---------------------------
# Run with: uvicorn filename:app --reload
# ---------------------------
import uvicorn
if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8080) 





    