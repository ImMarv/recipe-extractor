# Video to recipe project
This tool will be a small, quick project I intend to make really quickly.

## What the tool does, step by step
1. Download the video
2. Extract the audio transcript from the video with an audio-to-text processor.
3. Send the text transcript to an AI to format the recipe in 3 distinct parts
4. Show everything using nice UI or just export a PDF.
5. Profit??

### What the format should look like
- Ingredients
	- Ingredient
	- Amount
- Directions (in a line by line style format)
	- Timings and temperatures are important!
## Tools needed
- yt-dlp for scraping
- a speech-to-text model/api (like whisper)
- an llm model to format the transcript
- pydantic for data object modelling


## More detail
1. Download the video
	1. Step 0: Check the video's metadata. Can we find a recipe in the comments with specific keywords? If we can, then we don't even need to download the video.
		1. Check video description and extract keywords related to cooking, recipes and food.
		2. Check pinned comments on instagram for specific recipe like values.
	2. Step 1: We peek 5 to 10 seconds of the video. Is it a video that might be relevant? If so, then we send it for processing.
	3. Note: What format is most ideal to use? Do we download the video itself, or do we download just the audio? Can I even download it? Is it a very long video?
2. Extract an audio transcript
	1. We will use Whisper, but this should realistically be model agnostic. Most likely Groq's version for cheaper rates.
	2. All we need is the audio, and whisper's processing.
3. Send the text transcript to an LLM
	1. Use a strict system prompt to only output structured JSON that matches the recipe schema (in this case, the title, yield, ingredients, equipment and instructions)
	2. Once that is done, we can simply read the JSON and format it as needed.
4. Profit??

### The JSON structure
``` JSON
{ 
	"title": "brownies", 
	"ingredients": [
		 { 
			 "item": "flour",
			 "yield": "500g" 
		 },
		 { 
			 "item": "cocoa powder",
			 "yield": "500g" 
		 },
	 ], 
	"equipment": [],
	"instructions": [
		"mix dry ingredients", 
		"mix wet ingredients", 
		"combine them" 
	] 
}
```
## ML Tools
This will use some machine learning. Important to outline what we'll do
### Recipe Identifier - TF-IDF with Naive Bayes
The recipe identifier is an ideal way to discern between recipes and non recipe texts. This should allow me to essentially create a system that can correctly identify what is a recipe and what isn't. It will use a 2.9 million dataset from Kaggle: https://www.kaggle.com/datasets/wilmerarltstrmberg/recipe-dataset-over-2m/data and a dataset from Kaggle.
#### Pre-processing
Pre-processing will be a 2 step process: cleaning and stemming. Remember:
1. Cleaning involves keeping the text to strictly text. No symbols or numbers
2. Stemming involves changing related words to the root of itself. 

Lemmatization is unnecessary, as the approach we took should do it by itself!
 As we're using two columns from the dataset that seem to be fairly clean, the only real thing to do before this is to lowercase everything. 

## The logic
We have various separate modules that each do separate tasks:
1. Intake - The intake reads and verifies the input obtained from the video/source. The intake's job is solely to check the input and send it to the required service based on a final decision and other checks (the main one is if it a recipe or not).
2. Transcription - The transcription service is essentially the speech to text system. It gets the audio from the source video, and turns the speech into text. The system will be system agnostic, so it works with any API.
3. Normalization - The normalization service turns free flow text into a structured file (JSON). In this step we use an LLM. We could make a light check to ensure we are formatting a valid recipe before normalizing. This exclusively takes inputs from both the intake service and the transcription service
4. Output - The output simply beautifies the structure of the file into something more visually appealing.

In general, the flow of the program is shown in the flow-diagram.drawio file.