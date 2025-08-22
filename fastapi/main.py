from fastapi import FastAPI
from src.books.routes import book_router


# Inside main.py title


version = 'v1'

app = FastAPI(
    title='Bookly',
    description='A RESTful API for a book review web service',
    version=version,
)

app.include_router(book_router,prefix=f"/api/{version}/books", tags=['books'])
@app.get("/")
async def root():
    return {"message": "Welcome to Bookly API", "version": version}