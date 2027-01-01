from pathlib import Path

from lib.search_utils import load_dataset
from nltk.stem import PorterStemmer

BASE_DIR = Path(__file__).resolve().parent.parent.parent

def search_logic(query , limit):
    file_path = BASE_DIR / "data" / "stopwords.txt"
    with open(file_path, "r") as f:
        stopwords = f.read()

    stopwordsList = stopwords.lower().translate(
        {ord("!"): None, ord("."): None, ord(","): None, ord("-"): None}
    ).splitlines()

    dataset = load_dataset()
    formattedQuery = query.lower().translate(
        {ord("!"): None, ord("."): None, ord(","): None, ord("-"): None}
    ).split()
    query_tokens = [
        unitQuery for unitQuery in formattedQuery if unitQuery not in stopwordsList
    ]
    stemmer = PorterStemmer()

    result = []
    for movie in dataset:
        formattedMovie = movie["title"].lower().translate(
            {ord("!"): None, ord("."): None, ord("-"): None}
        ).split()
        movie_tokens = [
            unitMovie for unitMovie in formattedMovie if unitMovie not in stopwordsList
        ]
        movie_tokens = [stemmer.stem(token) for token in movie_tokens]
        query_tokens = [stemmer.stem(token) for token in query_tokens]
        
        if any(
            queryToken in movieToken
            for movieToken in movie_tokens
            for queryToken in query_tokens
        ):
            result.append(movie["title"])
            if len(result) == limit:
                break

    return result



        # for movieToken in formattedMovie:
        #     for stop in stopwordsList:
        #         if stop in movieToken:
        #             continue


        #     for queryToken in formattedQuery:
        #         for stop in stopwordsList:
        #             if stop in movieToken:
        #                 continue
        #         if queryToken in movieToken:

        #             result.append(movie["title"])
                #     if formattedQuery in formattedMovie:
                #         # print(movie["title"])
                #         result.append(movie["title"])


    #     if len(result) == limit:
    #         break

    # return result
