from flask import Blueprint, render_template, request, jsonify
from app.controllers.queue_controller import QueueController
from app.controllers.search_controller import SearchController

search_bp = Blueprint('/search',__name__)

@search_bp.route('/search', methods=['GET','POST'])
def search():
    if request.method == 'POST':
        query = request.form.get('query')
        print('valor do query',query)
        results = SearchController.search_songs(query=query)
        print("rota valor do result", results)
        return render_template('search.html',results=results)
    
    return render_template('search.html')

@search_bp.route('/add_to_queue', methods=['POST'])
def add_to_queue():
    data = request.get_json()
    print("data no add",data)
    song = data.get('song')
    print("song add",song)
    
    

    if not song:
        return jsonify({'success':False, 'message': 'Nenhum musica foi enviada'}),400


    #song = request.form.get('song')
    print("queue01")
    QueueController.add_to_queue(song=song)
    print("queue02")
    return jsonify({'success':True, 'message': 'Musica adicionada a fila com sucesso!'})