# AI Study Assistant

A command line tool that uses the Groq API to create study plans and answer follow up questions on any topic.

Note: This project uses the Groq API instead of Gemini, because Gemini's free tier 
was returning a quota limit of 0 at the time of building this, a known issue affecting 
multiple students in our cohort. Groq offers a similar free tier with the Llama model 
and the same prompt engineering principles apply.

## How to run it

1. Clone this repo
2. Create a virtual environment and activate it
3. Run: pip install -r requirements.txt
4. Create a .env file based on .env.example and add your own Groq API key
5. Run: python study_assistant.py

## Prompt engineering writeup

**1. What role did you assign and why?**
I assigned the role of a calm structured study planning assistant. I chose this framing because I wanted short organised answers, not a chatty tone that rambles.

**2. What format did you specify and how did you enforce it?**
I asked for a numbered list of subtopics with one short line under each, and I capped the whole reply at 150 words to stop it from writing long paragraphs.

**3. What happens with no system prompt?**
when I did not used system prompt it gave me a exact formula in breif but when i used it gave me a overview .
