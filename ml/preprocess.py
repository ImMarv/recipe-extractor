from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer


class Preprocessor:
    def __init__(self):
        self.stop_words = set(stopwords.words("english"))
        self.stemmer = PorterStemmer()
        self.lemmatizer = WordNetLemmatizer()

    def remove_stopwords(self, text):
        """Remove stopwords from the input text

        Args:
            text (str): The input text
        Returns:
            str: The text without stopwords
        """
        words = text.split()
        filtered_words = [word for word in words if word.lower() not in self.stop_words]
        return " ".join(filtered_words)

    def stem_text(self, text):
        """Stem the input text

        Args:
            text (str): The input text
        Returns:
            str: The stemmed text
        """
        words = text.split()
        stemmed_words = [self.stemmer.stem(word) for word in words]
        return " ".join(stemmed_words)

    def lemmatize_text(self, text):
        """Lemmatize the input text

        Args:
            text (str): The input text
        Returns:
            str: The lemmatized text
        """
        lemmatized_words = [
            [self.lemmatizer.lemmatize(word) for word in text.split()]
            for text in text.split()
        ]
        return text  # Return the original text for now
