

import ollama
import json

response = ollama.chat(
    model='qwen3-vl:8b',
    messages=[{
        'role': 'user',
        'content': '''Carefully read this timetable image. 

Step 1: Read every cell in the timetable carefully
Step 2: Identify all courses (NOT "Research activities")
Step 3: For each course, find the exact day, time, room, and instructor
Step 4: Output as JSON

IMPORTANT:
- Only use information you can SEE in the image
- Do NOT invent any names, rooms, or times
- If you cannot read something clearly, use null

After your analysis, output the final result as JSON inside ```json``` tags:
{
  "semester": "",
  "program": "",
  "schedule": [
    {
      "course_name": "",
      "day": "",
      "time_start": "",
      "time_end": "",
      "room": "",
      "instructor": ""
    }
  ]
}''',
        'images': ['img1.jpeg']
    }]
)

text = response['message']['content']
print("=== Full Response ===")
print(text)

# Extract JSON from response
import re
json_match = re.search(r'```json\s*(.*?)\s*```', text, re.DOTALL)
if json_match:
    try:
        data = json.loads(json_match.group(1))
        print("\n=== Extracted JSON ===")
        print(json.dumps(data, indent=2, ensure_ascii=False))
        
        with open('output.json', 'w') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print("\n✅ Saved to output.json")
    except:
        print("Failed to parse JSON")
else:
    print("No JSON block found")