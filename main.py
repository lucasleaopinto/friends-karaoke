# from flask import Flask, request, jsonify
# from googleapiclient.discovery import build

# app = Flask(__name__)

# API_KEY = "minha"
# YOUTUBE_API_SERVICE_NAME = 'youtube'
# YOUTUBE_API_VERSION = 'v3'

# youtube =  build(YOUTUBE_API_SERVICE_NAME,YOUTUBE_API_VERSION, developerKey=API_KEY)

# #fila
# queue = []

# @app.route('/search', methods=['GET'])
# def search():
#     query = request.args.get('query')
#     if not query:
#             return jsonify({'error':'query is required'}),400
    

#     search_response = youtube.search().list(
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

# @app.route('/add_to_queue', methods=['POST'])
# def add_to_queue():
#     data = request.json
#     video_id = data.get('video_id')
#     title = data.get('title')

#     if not video_id or not title:
#           return jsonify({'error': 'Video ID and Title are required'}), 400

#     queue.append({'video_id':video_id,'title':title})
#     return jsonify({'message': 'Added to queue', 'queue': queue})

# @app.route('/get_queue',methods=['GET'])
# def get_queue():
#     return jsonify(queue)

# if __name__ == '__main__':
#      app.run(debug=True)
