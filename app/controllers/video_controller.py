import os
from pytube import YouTube


class VideoController:
    @staticmethod
    def download_video(video_url, output_folder='app/static/videos'):
        """
            Download do video
        """
        try:
            if not os.path.exists(output_folder):
                os.makedirs(output_folder)

            yt = YouTube(url=video_url)

            stream = yt.streams.get_highest_resolution()
            stream.download(output_path=output_folder)
            print(f"video baixado com sucesso: {yt.title}")
            return os.path.join(output_folder, stream.default_filename)

        except Exception as e:
            print(f"Erro ao baixar video: {e}")
            return None
