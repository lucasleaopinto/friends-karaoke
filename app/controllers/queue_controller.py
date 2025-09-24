
class QueueController:
    queue = []

    @staticmethod
    def add_to_queue(song):
        print("controlerqueue001")
        QueueController.queue.append(song)
        print("lista queue",QueueController.queue)

    @staticmethod
    def get_queue():
        current_song = QueueController.queue[0] if QueueController.queue else None
        return current_song, QueueController.queue[1:]