from pathlib import Path

from lib.search_utils import load_dataset

BASE_DIR = Path(__file__).resolve().parent.parent.parent

def search_logic(query , limit):
    # print(f"QUERY {query}")
    file_path = BASE_DIR / "data" / "stopwords.txt"
    with open(file_path,"r") as f:
        stopwords= f.read()

    stopwordsList = stopwords.lower().translate({ord('!'): None, ord('.'): None, ord(','): None, ord('-'): None}).splitlines()


    dataset = load_dataset()
    # print(f"DATASET {dataset}")
    query_tokens = []
    formattedQuery = query.lower().translate({ord('!'): None, ord('.'): None, ord(','): None, ord('-'): None}).split()
    for unitQuery in formattedQuery:
        if unitQuery not in stopwordsList:
            query_tokens.append(query)


    result = []
    for movie in dataset:
        formattedMovie = movie["title"].lower().translate({ord('!'): None, ord('.'): None, ord('-'): None}).split()
        movie_tokens= []

        for unitMovie in formattedMovie:
            if unitMovie in stopwordsList:
                movie_tokens.append(unitMovie)

        found = False

        for movieToken in movie_tokens:
            for queryToken in query_tokens:
                if queryToken in movieToken:
                    found = True
            if found== True:
                break

        if found:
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
