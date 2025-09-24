from flask import Blueprint, render_template
from app.controllers.queue_controller import QueueController

player_bp = Blueprint('player',__name__)

@player_bp.route('/player')
def player():
    #otém musica da fila
    current_song, queue = QueueController.get_queue()
    return render_template('player.html',current_song=current_song,queue=queue)