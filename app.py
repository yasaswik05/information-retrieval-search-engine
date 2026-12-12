
import streamlit as st
from search_engine import SearchEngine
import re
from pathlib import Path
import pandas as pd

st.set_page_config(
    page_title="Information Retrieval Search Engine",
    layout="wide"
)

st.title("Information Retrieval Search Engine")

st.write("BITS Pilani - Information Retrieval Assignment 1")

dataset_folder = Path(__file__).resolve().parent / "dataset"
@st.cache_data
def load_documents():
    documents = {}

    for file_path in sorted(dataset_folder.glob("*.txt")):
        documents[file_path.name] = file_path.read_text(
            encoding="utf-8"
        )

    return documents

documents = load_documents()

st.sidebar.header("Dataset Information")
st.sidebar.write("Total Documents:", len(documents))
st.sidebar.divider()

st.sidebar.header("Upload Dataset")

uploaded_files = st.sidebar.file_uploader(
    "Upload text documents",
    type=["txt"],
    accept_multiple_files=True,
    help="Select multiple TXT files to upload."
)

if uploaded_files:
    st.sidebar.success(
        f"{len(uploaded_files)} files selected successfully!"
    )

    st.sidebar.write("Uploaded filenames:")

    for uploaded_file in uploaded_files:
        st.sidebar.write(uploaded_file.name)


@st.cache_resource
def initialize_search_engine():

    engine = SearchEngine(
    Path(__file__).resolve().parent / "dataset"
)

    engine.build_inverted_index()
    engine.build_biword_index()
    engine.build_positional_index()
    engine.build_balanced_bst()
    engine.build_btree()

    return engine

engine = initialize_search_engine()

# Add uploaded documents to the search engine
if uploaded_files:

    uploaded_documents = {}

    for uploaded_file in uploaded_files:

        text = uploaded_file.getvalue().decode(
            "utf-8",
            errors="replace"
        )

        uploaded_documents[uploaded_file.name] = text

    # Create a separate engine for the uploaded dataset
    engine = SearchEngine(
        Path(__file__).resolve().parent / "dataset"
    )

    engine.add_uploaded_documents(uploaded_documents)

    # Rebuild indexes to include uploaded documents
    engine.build_inverted_index()
    engine.build_biword_index()
    engine.build_positional_index()
    engine.build_balanced_bst()
    engine.build_btree()

    st.sidebar.success(
        "Uploaded documents indexed successfully!"
    )

# Display the actual searchable document count
st.sidebar.write(
    "Searchable Documents:", len(engine.documents)
)

st.subheader("Document Search")

search_method = st.selectbox(
    "Select Search Technique",
    [
        "Keyword Search",
        "Boolean AND",
        "Boolean OR",
        "Biword Search",
        "Positional Search",
        "Balanced BST",
        "B-Tree",
        "Wildcard Search",
        "Spelling Suggestions"
    ]
)

if search_method in ["Boolean AND", "Boolean OR"]:
    word1 = st.text_input("Enter first word")
    word2 = st.text_input("Enter second word")
else:
    query = st.text_input("Enter your search query")

if st.button("Search"):

    try:
        results = []
        suggestions = []
        matching_words = []

        if search_method in ["Boolean AND", "Boolean OR"]:

            operator = "AND" if search_method == "Boolean AND" else "OR"

            results = engine.boolean_search(
                word1, word2, operator
            )

        elif search_method == "Keyword Search":
            results = engine.keyword_search(query)

        elif search_method == "Biword Search":
            results = engine.biword_search(query)

        elif search_method == "Positional Search":
            results = engine.positional_search(query)

        elif search_method == "Balanced BST":
            results = engine.bst_search(query)

        elif search_method == "B-Tree":
            results = engine.btree_search(query)

        elif search_method == "Wildcard Search":
            matching_words, results = engine.wildcard_search(query)
            st.write("Matching words:", matching_words)

        elif search_method == "Spelling Suggestions":
            suggestions = engine.spelling_suggestions(query)

            if suggestions:
                st.write("Suggested corrections:", suggestions)
            else:
                st.info("No spelling suggestions found.")

        if search_method != "Spelling Suggestions":

            st.success(f"Found {len(results)} matching documents.")

            for document_name in results:

                with st.expander(document_name):
                    st.write(engine.documents[document_name][:2000])

    except ValueError as error:
        st.warning(str(error))
    except Exception as error:
        st.error(f"Search failed: {error}")

# Text Preprocessing Demonstration
st.divider()

st.header("Text Preprocessing Demonstration")

sample_text = st.text_area(
    "Enter text to see preprocessing results",
    value="The students are learning machine-learning technologies."
)

if st.button("Process Text"):

    result = engine.preprocess_text(sample_text)

    st.subheader("1. Tokenization")
    st.write(result["tokens"])

    st.subheader("2. Stop-word Removal")
    st.write(result["filtered_tokens"])

    st.subheader("3. Stemming")
    st.write(result["stemmed_tokens"])

    st.subheader("4. Lemmatization")
    st.write(result["lemmatized_tokens"])

# Hyphen Handling Comparison
st.divider()

st.header("Hyphen Handling Comparison")

hyphen_text = st.text_input(
    "Enter text containing hyphenated words",
    value="machine-learning is a well-known technique"
)

hyphen_option = st.selectbox(
    "Select Hyphen Handling Method",
    [
        "Split Hyphenated Words",
        "Join Hyphenated Words",
        "Preserve Hyphenated Words"
    ]
)

if st.button("Process Hyphens"):

    import re

    if hyphen_option == "Split Hyphenated Words":
        processed_text = hyphen_text.replace("-", " ")
        tokens = re.findall(r"[a-z]+", processed_text.lower())

    elif hyphen_option == "Join Hyphenated Words":
        processed_text = hyphen_text.replace("-", "")
        tokens = re.findall(r"[a-z]+", processed_text.lower())

    else:
        tokens = re.findall(
            r"[a-z]+(?:-[a-z]+)*",
            hyphen_text.lower()
        )

    st.subheader("Processed Tokens")
    st.write(tokens)

    st.info(
        "Different hyphen handling methods can produce "
        "different indexed terms and search results."
    )

# Stemming vs Lemmatization Comparison
st.divider()

st.header("Stemming vs Lemmatization Comparison")

comparison_text = st.text_input(
    "Enter words to compare",
    value="studies running technologies students"
)

if st.button("Compare Stemming and Lemmatization"):

    import re
    import pandas as pd

    words = re.findall(
        r"[a-z]+",
        comparison_text.lower()
    )

    comparison_results = []

    for word in words:

        stemmed = engine.stemmer.stem(word)
        lemmatized = engine.lemmatizer.lemmatize(word)

        comparison_results.append({
            "Original Word": word,
            "Stemming": stemmed,
            "Lemmatization": lemmatized
        })

    comparison_df = pd.DataFrame(comparison_results)

    st.dataframe(
        comparison_df,
        use_container_width=True
    )

    st.info(
        "Stemming applies word-reduction rules, while "
        "lemmatization produces dictionary-based forms. "
        "The lemmatizer currently uses the default noun setting."
    )

# Experimental Performance Comparison
st.divider()

st.header("Experimental Performance Comparison")

st.subheader("Inverted Index vs Balanced BST vs B-Tree")

performance_file = (
    Path(__file__).resolve().parent / "keyword_performance.csv"
)

if performance_file.exists():

    performance_data = pd.read_csv(performance_file)

    st.dataframe(
        performance_data,
        use_container_width=True
    )

    # Calculate average search time for each technique
    average_performance = (
        performance_data
        .groupby("Method")["Average Time (ms)"]
        .mean()
        .reset_index()
    )

    st.subheader("Average Search Time by Technique")

    st.bar_chart(
        average_performance.set_index("Method")
    )

    st.info(
        "The inverted index showed the lowest average "
        "search time across the five tested queries. "
        "Results may vary across execution environments."
    )

else:
    st.warning("Keyword performance results file not found.")

# Biword vs Positional Index Comparison
st.divider()

st.header("Biword vs Positional Index Comparison")

phrase_file = (
    Path(__file__).resolve().parent / "phrase_performance.csv"
)

if phrase_file.exists():

    phrase_data = pd.read_csv(phrase_file)

    st.subheader("Phrase Search Performance")

    st.dataframe(
        phrase_data,
        use_container_width=True
    )

    st.subheader("Average Phrase Search Time")

    chart_data = phrase_data.set_index("Method")[
        "Average Time (ms)"
    ]

    st.bar_chart(chart_data)

    st.info(
        "The Biword Index was faster for the tested "
        "two-word phrase 'grand jury'. Both techniques "
        "returned the same four documents. "
        "The Positional Index also supports longer phrases."
    )

else:
    st.warning("Phrase performance results file not found.")

# Biword False Positive Demonstration
st.divider()

st.header("Biword False Positive Demonstration")

st.write(
    "This example demonstrates how checking individual "
    "biwords independently can produce a false positive "
    "for longer phrase searches."
)

demo_document = st.text_area(
    "Example Document",
    value="new york is beautiful. I visited york city."
)

demo_phrase = st.text_input(
    "Search Phrase",
    value="new york city"
)

if st.button("Compare Phrase Matching"):

    import re

    document_tokens = re.findall(
        r"[a-z]+",
        demo_document.lower()
    )

    phrase_tokens = re.findall(
        r"[a-z]+",
        demo_phrase.lower()
    )

    document_biwords = set(
        zip(document_tokens, document_tokens[1:])
    )

    query_biwords = list(
        zip(phrase_tokens, phrase_tokens[1:])
    )

    # Naive biword matching
    biword_match = (
        bool(query_biwords)
        and all(
            pair in document_biwords
            for pair in query_biwords
        )
    )

    # Exact positional matching
    positional_match = (
        bool(phrase_tokens)
        and any(
            document_tokens[i:i + len(phrase_tokens)]
            == phrase_tokens
            for i in range(
                len(document_tokens) - len(phrase_tokens) + 1
            )
        )
    )

    st.write("Biword Match:", biword_match)
    st.write("Positional Match:", positional_match)

    if biword_match and not positional_match:
        st.warning(
            "False Positive Detected: Both biwords exist, "
            "but the complete phrase does not occur consecutively."
        )
    elif positional_match:
        st.success("Exact phrase found.")
    else:
        st.info("Phrase not found.")
