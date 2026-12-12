# Information Retrieval Assignment 1

## Project Overview

This project implements an Information Retrieval Search Engine
using Python, NLTK, BTrees, and Streamlit.

## Dataset

The project uses 50 text documents selected from the
NLTK Brown Corpus.

Documents are stored in the dataset folder.

## Features

1. Text preprocessing

   * Tokenization
   * Lowercasing
   * Stop-word removal
   * Stemming
   * Lemmatization
2. Inverted Index
3. Boolean AND/OR Search
4. Biword Index
5. Positional Index
6. Balanced Binary Search Tree
7. B-Tree
8. Spelling Suggestions
9. Wildcard Search

## Project Files

* app.py: Streamlit application
* search\_engine.py: Search algorithms
* dataset/: Text documents
* keyword\_performance.csv: Keyword search experiments
* phrase\_performance.csv: Phrase search experiments
* phrase\_validation.csv: Phrase-search validation

## Installation

Install the required libraries:

&#x20;   pip install streamlit nltk pandas BTrees



Download NLTK resources:

&#x20;   python -m nltk.downloader stopwords wordnet omw-1.4



## Running the Application

Open a terminal in the project directory.

Run:

&#x20;   streamlit run app.py



The Streamlit application will start on port 8501 by default.

Access to the application depends on the lab's network configuration.

## Usage

1. Open the Streamlit application.
2. Select a search technique.
3. Enter the required search query.
4. Click Search.
5. Review the matching documents or spelling suggestions.

## Experimental Evaluation

The project compares:

* Inverted Index vs Balanced BST vs B-Tree
* Biword Index vs Positional Index

Search execution times are measured using
Python's time.perf\_counter().

Each tested query is executed 100 times.

## Limitations

* The dataset contains 50 documents.
* The current Biword Search supports two-word phrases.
* Spelling suggestions use textual similarity.
* Performance measurements depend on the execution environment.
* The application requires an accessible Streamlit port or proxy.

## Dataset Source

NLTK Brown Corpus.



**## Additional Features**



\### Dataset Upload

Users can upload multiple TXT documents through the Streamlit sidebar.

Uploaded documents are indexed and become searchable immediately.



\### Text Preprocessing Demonstration

The application displays tokenization, stop-word removal,

stemming, and lemmatization results.



\### Hyphen Handling Comparison

Three methods are supported:

\- Split hyphenated words

\- Join hyphenated words

\- Preserve hyphenated words



\### Stemming vs Lemmatization

The application compares Porter stemming and WordNet

lemmatization using sample words.



\### Experimental Visualizations

The application displays:

\- Inverted Index vs Balanced BST vs B-Tree performance

\- Biword Index vs Positional Index performance

\- Search execution-time charts



\### Biword False Positives

An interactive example demonstrates how naive biword

matching can produce false positives for longer phrases.



\### Application Testing

The search methods were tested using Streamlit AppTest.

The application was also tested locally through a browser.



**## Quick Start for Windows**



1\. Install Python if it is not already installed.

2\. Extract the project ZIP file.

3\. Open the IR\_Assignment1 folder.

4\. Double-click run\_app.bat.

5\. Wait for the required libraries and NLTK resources to install.

6\. The Streamlit application will start automatically.

7\. Open the Local URL displayed in the Command Prompt.



Note:

\- Internet access is required for the initial setup.

\- Keep the Command Prompt window open while using the application.

\- Subsequent launches reuse the existing Python environment.

