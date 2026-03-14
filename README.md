# learning_menu_check

A simple learning project that reads a an image of a menu from an internet and extracts the menu information into a structure file (json) to use for the user question about the menu.

# Installation
```
pip install -r requirements.txt
```
Create .env file to load anthropic API key
ANTHROPHIC_API_KEY=....

# Brief pipeline
1. Give the path to the file and question about the menu (i.e. python main.py "path_to_file.png", "Question about menu?")
2. The image will be loaded, resized and converted to grayscale to reduce token usage from LLM
3. Image encoded using utf-8 and passed to anthropic client. The encoding goes via byte writing.
4. The output with a bit of cleaning is loaded as a json file
5. The json output with the user question is send to as a second message
6. The message is printed out.

# Obvious improvements
1. The image is sent every single to anthropic api to extract json. Instead the result should be saved into drive and sent for information extraction if the image changes.
2. Allow user to adjust image manipulation as this can affect the results
3. General refacoring and cleaning the code as now it is a spaghetti-code (but enough as a learning project)

# Personal takes
1. It was surprising how easy it was to extract menu information from the image.
2. It was suprising how fast and cheap it was to extract this information and getting good results using Haiku model, I thought that I will need Sonnet at least.
3. Overall, it is cool that it has become rather easy to build things that you want but I see that the difficulty is the general design questions and response/answer validation.
4. The tool has an obvious security issue - the image can contain a lot of inappropriate, offensive, illegal information and without proper measures, the user with malicious intent could manipulate it.
