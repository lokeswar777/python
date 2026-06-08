#import fastapi
from fastapi import FastAPI # import FastAPI class from fastapi module as object

app=FastAPI() # create an instance of FastAPI class and assign it to variable app

"""
Methods:
1. GET: to retrieve data from the server
2. POST: to send data to the server and create a new resource
3. PUT: to update an existing resource on the server
4. DELETE: to delete a resource from the server
"""

@app.get("/") # decorator to define a GET endpoint at the root URL
def index(): # define a function to handle the GET request
    return {"message": "Hello, World!"} # return a JSON response with a message

# now run the application using the command: uvicorn myapi:app --reload
# use /docs to access the interactive API documentation provided by FastAPI
