
// Search e adiciona na lista
document.addEventListener('DOMContentLoaded', function () {
    //Fila de musicas
    // const queue = [];
    // const audioPlayer = document.getElementById('audio-palyer');
    // const audioSource = document.getElementById('audio-source');

    // //Funcao para adicionar musica a Fila
    // function addToQueue(songUrl) {
    //     queue.push(songUrl)
    //     console.log(`Musica adiciona a fila: ${songUrl}`)
    // }

    // //Funcao reproduzir a proxima musica
    // function playNext() {
    //     if (queue.length == 0) {
    //         console.log('A fila de musica está vazia.')
    //         return
    //     }

    //     const nextSong = queue.shift();
    //     audioSource.src = nextSong
    //     audioPlayer.load();
    //     audioPlayer.play();
    //     console.log(`Reproduzindo: ${nextSong}`)
    // }

    // audioPlayer.addEventListener('ended', playNext);

    const addToQueueButtons = document.querySelectorAll('.add-to-queue-btn');

    addToQueueButtons.forEach(button => {
        button.addEventListener('click', function () {
            //obtem a musica do repetivo botao
            //const song = this.previousElementSibiling.value;
            const form = this.closest('form');
            const songInput = form.querySelector('input[name="song"]');

            console.log(`botao clicado musica ${songInput.value}`);

            const song = songInput ? songInput.value : null;

            if (!song) {
                console.error('O valor de song está vazio ou não foi encontrrado');
                alert('Erro: Naão foi possível adicionar a música a fila');
                return;
            };
            //envia a requisicao ajax
            fetch('/add_to_queue', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ song: song })
            }).then(response => response.json())
                .then(data => {
                    console.log("value response data", data)
                    if (data.success) {
                        //exibe msg de confirmacao da adicao da musica

                        alert(`Musica "${song}" adicionada a fila com sucesso!`)
                    } else {
                        alert('Erro ao adicionar musica a fila no else')
                    }
                }).catch(error => {
                    console.error('Error:', error);
                    alert('Erro ao adicionar musica a fila')
                });

        });
    });
});