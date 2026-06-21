from fastapi_offline import FastAPIoffline
import app_db as db

app = FastAPIoffline()


@app.get("/movies")
def get_movies():
    return db.select_all_records()


@app.post("/movies")
def add_movie(title: str, year: str, country: str, imdb_rate: float):

    db.insret_record(title, year, country, imdb_rate)

    return {"message": "movie added successfully"}


@app.put("/movies/{movie_id}")
def update_movie(movie_id: int,title: str,year: str,country: str,imdb_rate: float):

    db.update_record_by_id(movie_id,title,year,country,imdb_rate)

    return {"message": "movie updated successfully"}


@app.delete("/movies/{movie_id}")
def delete_movie(movie_id: int):

    db.delete_record_by_id(movie_id)

    return {"message": "movie deleted successfully"}


# @app.get('/get_item/{index}')
# def get_item(index: int):
#     if index >= len(mylist):
#         return "index not found"
#     else:
#         return {f"your item" : {mylist[index]}}
    
# @app.get('/lastitem/')
# def get_lastitem():
#     if mylist:
#         return f"last item: {mylist[-1]}"
#     else:
#         return "not item in the last"
    
# @app.put('update_item/{new_item}')
# def update_item(old_item:int , new_item):
#     index = 0
#     if old_item in mylist:
#         index = mylist.index(old_item)
#         mylist[index] = new_item
#         return {'new mylist' : mylist}
#     else:
#         return {'item not found'}
    
# @app.delete('/delete_index/')
# def delete_index(index: int):
#     if index < len(mylist):
#         result = mylist.pop(index)
#         return {f'{result} deleted from list'}
#     else:
#         return {'index not found'}
    
# @app.delete('/delete_item/')
# def delete_item(item= int):
#     if item in mylist:
#         mylist.remove(item)
#         return {'mylist': mylist}
#     else:
#         return {'not found item'}
    
# @app.get('/revers_list/')
# def get_revers_list():
#     return {f'reversed list: {mylist[::-1]}'}