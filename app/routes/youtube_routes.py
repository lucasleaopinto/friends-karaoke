from flask import Blueprint, render_template, request, jsonify, current_app, url_for
from googleapiclient.discovery import build
from app.controllers.video_controller import VideoController


youtube_bp = Blueprint('main', __name__)

queue = []

# @youtube_bp.route('/search', methods=['GET'])
# def search():

#     service_name = current_app.config['YOUTUBE_API_SERVICE_NAME']
#     api_version = current_app.config['YOUTUBE_API_VERSION']
#     api_key = current_app.config['API_KEY']

#     youtube_api =  build(serviceName=service_name,version=api_version, developerKey=api_key)
#     query = request.args.get('query')
#     if not query:
#             return jsonify({'error':'query is required'}),400
    

#     search_response = youtube_api.search().list(
#           q=query,
#           part='snippet',
#           maxResults=5,
#           type='video'
#     ).execute()

#     results = []
#     for item in search_response.get('items',[]):
#           video_id = item['id']['videoId']
#           title = item['snippet']['title']
#           results.append({'video_id':video_id,'title':title})

#     return jsonify(results)

@youtube_bp.route('/add_to_queue', methods=['POST'])
def add_to_queue():
    data = request.json
    video_id = data.get('video_id')
    title = data.get('title')

    if not video_id or not title:
          return jsonify({'error': 'Video ID and Title are required'}), 400

    queue.append({'video_id':video_id,'title':title})
    return jsonify({'message': 'Added to queue', 'queue': queue})

@youtube_bp.route('/get_queue',methods=['GET'])
def get_queue():
    return jsonify(queue)

@youtube_bp.route('/download', methods=['POST'])
def download():
      video_url = request.form.get('video_url')
      if not video_url:
           return jsonify({'error':'URL video is required'}),400
      
      output_path = VideoController.download_video(video_url=video_url)
      if output_path:
           video_url = url_for('static',filename=f'videos/{output_path.split("/")[-1]}')
           return jsonify({'message': 'Video baixado com sucesso!','video_url':video_url})
      else:
           return jsonify({'error':'Falla ao abaixar o video'}),500
      
@youtube_bp.route('/player')
def player():
     return render_template('youtube.html')

# @youtube_bp.route('/search', methods=['GET', 'POST'])
# def search():
    
#     if request.method == 'POST':
#          query = request.form.get('query')
#          if not query:
#               return render_template('search.html', error='Digite o nome de musica para deseja buscar.')
         
#     service_name = current_app.config['YOUTUBE_API_SERVICE_NAME']
#     api_version = current_app.config['YOUTUBE_API_VERSION']
#     api_key = current_app.config['API_KEY']

#     youtube_api =  build(serviceName=service_name,version=api_version, developerKey=api_key)
#     query = request.args.get('query')
#     if not query:
#             return jsonify({'error':'query is required'}),400
    

#     search_response = youtube_api.search().list(
#           q=query,
#           part='snippet',
#           maxResults=5,
#           type='video'
#     ).execute()

#     results = []
#     for item in search_response.get('items',[]):
#           video_id = item['id']['videoId']
#           title = item['snippet']['title']
#           results.append({'video_id':video_id,'title':title})

#     return jsonify(results)