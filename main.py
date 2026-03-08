from fastapi import FastAPI
from nltk.corpus import wordnet
import nltk

app = FastAPI()

# Download required data on startup
@app.on_event("startup")
def startup_event():
    nltk.download('wordnet')
    nltk.download('omw-1.4')

@app.get("/synonyms/{word}")
def get_synonyms(word: str):
    syns = wordnet.synsets(word)
    if not syns:
        return {"word": word, "synonyms": []}
    
    # Get all synonyms
    synonyms = []
    for syn in syns:
        for lemma in syn.lemmas():
            synonyms.append(lemma.name())
    
    return {
        "word": word,
        "synset": syns[0].name(),
        "lemma": syns[0].lemmas()[0].name(),
        "definition": syns[0].definition(),
        "examples": syns[0].examples(),
        "all_synonyms": list(set(synonyms))  # Remove duplicates
    }