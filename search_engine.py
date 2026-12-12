
import re
from pathlib import Path
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer
import nltk

# Ensure required NLTK resources are available
for resource in ["stopwords", "wordnet", "omw-1.4"]:
    nltk.download(resource, quiet=True)

class SearchEngine:

    def __init__(self, dataset_folder):

        self.dataset_folder = Path(dataset_folder)

        self.documents = {}

        self.stop_words = set(stopwords.words("english"))
        self.stemmer = PorterStemmer()
        self.lemmatizer = WordNetLemmatizer()

        self.load_documents()

    def load_documents(self):

        for file_path in sorted(self.dataset_folder.glob("*.txt")):

            text = file_path.read_text(encoding="utf-8")

            self.documents[file_path.name] = text

    def add_uploaded_documents(self, uploaded_documents):

        for filename, text in uploaded_documents.items():
            self.documents[filename] = text


    def preprocess_text(self, text):

        text = text.lower()

        tokens = re.findall(r"\b[a-z]+\b", text)

        filtered_tokens = [
            word for word in tokens
            if word not in self.stop_words
        ]

        stemmed_tokens = [
            self.stemmer.stem(word)
            for word in filtered_tokens
        ]

        lemmatized_tokens = [
            self.lemmatizer.lemmatize(word)
            for word in filtered_tokens
        ]

        return {
            "tokens": tokens,
            "filtered_tokens": filtered_tokens,
            "stemmed_tokens": stemmed_tokens,
            "lemmatized_tokens": lemmatized_tokens
        }

    def build_inverted_index(self):

        from collections import defaultdict

        self.inverted_index = defaultdict(set)

        for document_name, text in self.documents.items():

            processed = self.preprocess_text(text)

            for word in processed["stemmed_tokens"]:

                self.inverted_index[word].add(document_name)

    def keyword_search(self, query):

        words = re.findall(r"[a-z]+", query.lower())

        if not words:
            return []

        # Apply the same preprocessing as the documents
        words = [
            self.stemmer.stem(word)
            for word in words
            if word not in self.stop_words
        ]

        if not words:
            return []

        matching_docs = set(
            self.inverted_index.get(words[0], set())
        )

        for word in words[1:]:
            matching_docs &= self.inverted_index.get(word, set())

        return sorted(matching_docs)

    def boolean_search(self, word1, word2, operator="AND"):

        # Apply the same preprocessing used for indexing
        def normalize(word):
            tokens = re.findall(r"[a-z]+", word.lower())

            return [
                self.stemmer.stem(token)
                for token in tokens
                if token not in self.stop_words
            ]

        terms1 = normalize(word1)
        terms2 = normalize(word2)

        if len(terms1) != 1 or len(terms2) != 1:
            raise ValueError("Enter one searchable word in each field")

        docs1 = self.inverted_index.get(terms1[0], set())
        docs2 = self.inverted_index.get(terms2[0], set())

        if operator.upper() == "AND":
            results = docs1.intersection(docs2)

        elif operator.upper() == "OR":
            results = docs1.union(docs2)

        else:
            raise ValueError("Operator must be AND or OR")

        return sorted(results)

    def build_biword_index(self):

        from collections import defaultdict

        self.biword_index = defaultdict(set)

        for document_name, text in self.documents.items():

            tokens = re.findall(r"[a-z]+", text.lower())

            for i in range(len(tokens) - 1):

                biword = (tokens[i], tokens[i + 1])

                self.biword_index[biword].add(document_name)

    def biword_search(self, phrase):

        words = re.findall(r"[a-z]+", phrase.lower())

        if len(words) != 2:
            raise ValueError("Enter exactly two words")

        return sorted(
            self.biword_index.get(tuple(words), set())
        )

    def build_positional_index(self):

        from collections import defaultdict

        self.positional_index = defaultdict(
            lambda: defaultdict(list)
        )

        for document_name, text in self.documents.items():

            tokens = re.findall(r"[a-z]+", text.lower())

            for position, word in enumerate(tokens):

                self.positional_index[word][document_name].append(position)

    def positional_search(self, phrase):

        words = re.findall(r"[a-z]+", phrase.lower())

        if not words:
            return []

        candidate_docs = set(
            self.positional_index.get(words[0], {}).keys()
        )

        for word in words[1:]:
            candidate_docs &= set(
                self.positional_index.get(word, {}).keys()
            )

        matching_docs = []

        for doc in candidate_docs:

            first_positions = self.positional_index[words[0]][doc]

            position_sets = [
                set(self.positional_index[word][doc])
                for word in words[1:]
            ]

            for start_pos in first_positions:

                if all(
                    start_pos + offset in positions
                    for offset, positions in enumerate(
                        position_sets, start=1
                    )
                ):
                    matching_docs.append(doc)
                    break

        return sorted(matching_docs)

    def build_balanced_bst(self):

        class BSTNode:
            def __init__(self, key, documents):
                self.key = key
                self.documents = documents
                self.left = None
                self.right = None

        def build_tree(items):

            if not items:
                return None

            mid = len(items) // 2

            key, documents = items[mid]

            node = BSTNode(key, documents)

            node.left = build_tree(items[:mid])
            node.right = build_tree(items[mid + 1:])

            return node

        sorted_items = sorted(self.inverted_index.items())

        self.bst_root = build_tree(sorted_items)

    def bst_search(self, query):

        words = re.findall(r"[a-z]+", query.lower())

        if len(words) != 1:
            raise ValueError("Enter exactly one word")

        word = self.stemmer.stem(words[0])

        current = self.bst_root

        while current is not None:

            if word == current.key:
                return sorted(current.documents)

            elif word < current.key:
                current = current.left

            else:
                current = current.right

        return []

    def build_btree(self):

        from BTrees.OOBTree import OOBTree

        self.btree_index = OOBTree()

        for word, documents in self.inverted_index.items():
            self.btree_index[word] = set(documents)

    def btree_search(self, query):

        words = re.findall(r"[a-z]+", query.lower())

        if len(words) != 1:
            raise ValueError("Enter exactly one word")

        word = self.stemmer.stem(words[0])

        return sorted(
            self.btree_index.get(word, set())
        )

    def spelling_suggestions(self, query, max_suggestions=5):

        import difflib

        words = re.findall(r"[a-z]+", query.lower())

        if len(words) != 1:
            return []

        # Use the original vocabulary for readable suggestions
        vocabulary = set()

        for text in self.documents.values():
            vocabulary.update(
                re.findall(r"[a-z]+", text.lower())
            )

        suggestions = difflib.get_close_matches(
            words[0],
            sorted(vocabulary),
            n=max_suggestions,
            cutoff=0.6
        )

        return suggestions

    def wildcard_search(self, pattern):

        pattern = pattern.lower().strip()

        if not pattern or not re.fullmatch(r"[a-z*]+", pattern):
            return [], []

        # Convert wildcard pattern into a regular expression
        regex_pattern = "^" + re.escape(pattern).replace(
            r"\*", ".*"
        ) + "$"

        regex = re.compile(regex_pattern)

        matching_words = []
        matching_documents = set()

        # Use the original vocabulary from the positional index
        for word in self.positional_index.keys():

            if regex.fullmatch(word):

                matching_words.append(word)

                matching_documents.update(
                    self.positional_index[word].keys()
                )

        return sorted(matching_words), sorted(matching_documents)
