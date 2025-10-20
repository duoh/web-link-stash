import requests
from bs4 import BeautifulSoup
from sumy.parsers.html import HtmlParser
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer as Summarizer
from sumy.nlp.stemmers import Stemmer
from sumy.utils import get_stop_words

LANGUAGE = "english"
SENTENCES_COUNT = 5

def get_link_data(url):
    """
    Fetches a URL, extracts the article text, summarizes it, and generates tags.
    """
    # Fetch and parse the HTML
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'html.parser')

    # Get title
    title = soup.title.string

    # Get text for summarization
    parser = HtmlParser.from_url(url, Tokenizer(LANGUAGE))
    stemmer = Stemmer(LANGUAGE)
    summarizer = Summarizer(stemmer)
    summarizer.stop_words = get_stop_words(LANGUAGE)

    summary_sentences = []
    for sentence in summarizer(parser.document, SENTENCES_COUNT):
        summary_sentences.append(str(sentence))
    summary = " ".join(summary_sentences)


    # Generate simple tags from the text
    tags = generate_tags(parser.document.words)

    return title, summary, tags

def generate_tags(words):
    """
    A very simple tag generator that picks out some of the most frequent words.
    """
    word_freq = {}
    for word in words:
        if len(word) > 4:  # Ignore short words
            word_freq[word] = word_freq.get(word, 0) + 1

    # Get the 5 most frequent words as tags
    sorted_words = sorted(word_freq, key=word_freq.get, reverse=True)
    return sorted_words[:5]


