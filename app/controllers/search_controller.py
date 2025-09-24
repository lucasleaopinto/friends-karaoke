from flask import current_app, jsonify, request
from googleapiclient.discovery import build


class SearchController:

    # service_name = current_app.config['YOUTUBE_API_SERVICE_NAME']
    # api_version = current_app.config['YOUTUBE_API_VERSION']
    # api_key = current_app.config['API_KEY']

    # youtube_api =  build(serviceName=service_name,version=api_version, developerKey=api_key)

    @staticmethod
    def search_songs(query):
        print("dentro controler")
        service_name = current_app.config['YOUTUBE_API_SERVICE_NAME']
        api_version = current_app.config['YOUTUBE_API_VERSION']
        api_key = current_app.config['API_KEY']

        youtube_api = build(serviceName=service_name,
                            version=api_version, developerKey=api_key)

        # query = request.args.get('query')
        if not query:
            return jsonify({'error': 'query is required'}), 400

        search_response = youtube_api.search().list(
            q=query,
            part='snippet',
            maxResults=5,
            type='video'
        ).execute()

        results = []
        for item in search_response.get('items', []):
            video_id = item['id']['videoId']
            title = item['snippet']['title']
            results.append({'video_id': video_id, 'title': title})

        print("aqui results", results)

        return results
