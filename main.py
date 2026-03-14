import base64
from pathlib import Path
from dotenv import load_dotenv
from anthropic import Anthropic
import sys
import io
from PIL import Image
import pprint
import json

load_dotenv()
client = Anthropic()

image_path = Path(sys.argv[1]) #path is passed in the terminal when running the script
img = Image.open(image_path)
img = img.convert("L")
# Compress the image by resizing
img.thumbnail((1024,1024))

buffer = io.BytesIO()
img.save(buffer, format="PNG")
#img.show()


image_data = base64.b64encode(buffer.getvalue()).decode("utf-8")
print("Image length after utf-8: ", len(image_data))
#sys.exit()

suffix = image_path.suffix.lower()
media_type = {".jpg":"image/jpeg", ".jpeg":"image/jpeg", ".png":"image/png"}[suffix]
#print(media_type)

question = """Extract all dishes from this menu as JSON. For each dish include: original name that is mandarin chinese, german name, description (if available), price, and category. Return ONLY JSON, nothing else."""

response = client.messages.create(model="claude-haiku-4-5-20251001",
                                  max_tokens=1024,
                                  messages = [{"role":"user",
                                              "content":[{"type":"image", "source":{"type":"base64", "media_type":media_type, "data":image_data,}},
                                                          {"type":"text", "text":question},
                                                        ]
                                             }]
                                )
text = response.content[0].text

print("client response stop reason: ", response.stop_reason)

if text.startswith("```"):
    text = text.split("\n", 1)[1] # strip of the first line that has '```json'
    text = text.rsplit("```", 1)[0] # remove the last backticks

print(text)

print("*"*10)
result = json.loads(text)
print(json.dumps(result,indent=2))

for dish in result["dishes"]:
    if dish.get("price") is None:
        print(f"Warning: missing price for {dish['german_name']}")

question_about_menu = sys.argv[2]
prompt = f""" User has a questions about the menu:

Menu info:
{result}

Question:
{question_about_menu}
"""

response_1 = client.messages.create(model="claude-haiku-4-5-20251001",
                                    max_tokens=1024,
                                    messages = [{"role":"user",
                                                 "content":prompt}])

print(response_1.content[0].text)