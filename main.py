import base64
from pathlib import Path
from dotenv import load_dotenv
from anthropic import Anthropic
import sys
import io
from PIL import Image

load_dotenv()
client = Anthropic()

image_path = Path(sys.argv[1]) #path is passed in the terminal when running the script
img = Image.open(image_path)
# Compress the image by resizing
img.thumbnail((800,600))

buffer = io.BytesIO()
img.save(buffer, format="PNG")

image_data = base64.b64encode(buffer.getvalue()).decode("utf-8")
print("Image length after utf-8: ", len(image_data))

suffix = image_path.suffix.lower()
media_type = {".jpg":"image/jpeg", ".jpeg":"image/jpeg", ".png":"image/png"}[suffix]
#print(media_type)

response = client.messages.create(model="claude-haiku-4-5-20251001",
                                  max_tokens=1024,
                                  messages = [{"role":"user",
                                              "content":[{"type":"image", "source":{"type":"base64", "media_type":media_type, "data":image_data,}},
                                                          {"type":"text", "text":"What do you see in this image?"},
                                                        ]
                                             }]
                                )

print(response.content[0].text)