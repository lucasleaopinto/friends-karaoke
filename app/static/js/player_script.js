// variavel para armazenar a fila de video
let videoQueue = ["qeJyIS7HYQ","n7sefP9QLrg"]
let currentVideoIndex = 0

function getVideoQueue(){
    const videoId =  videoQueue[currentVideoIndex];
    const player = document.getElementById("youtube-player");
    player.src = `https://www.youtube.com/embed/${videoId}?autoplay=1&enablejsapi=1`;
    //player.src = `https://www.youtube.com/watch?v=${videoId}?autoplay=1&enablejsapi=1`;
    currentVideoIndex++;
}

//Funcao para carregar proximo video
function loadIndexVideo(){
    
    if (currentVideoIndex < videoQueue.length){
        getVideoQueue()
    } else {
        //showEmptyQueueMessage();
        alert("Não ha musica")
    }
}

//Funcao para inicializar o player com primeiro video
function initializePlayer(){
    if (videoQueue.length>0){
        getVideoQueue();
    } else {
        //showEmptyQueueMessage();
        alert("Não ha musica 02")
    }
}

//Renderiza a fila de video na pagina
function renderQueue(){
    const queueElement =  document.getElementById("video-queue");
    queueElement.innerHTML = "";
    videoQueue.forEach((videoId,index)=> {
        const listItem = document.createElement("li");
        listItem.textContent =  `Video ${index +1}: ${videoId}`;
        queueElement.appendChild(listItem);
    });
}

function showEmptyQueueMessage(){
    const queueElement =  document.getElementById("video-queue");
    if (queueElement){
        queueElement.innerHTML = "<p>A Fila de videos está vazia. Adicione música para começar</p>"
    } else {
        console.error("Elemento não encontrado com id video-queue")
    }
    // const listItem = document.createElement("li");
    // listItem.textContent =  " Fila de videos está vazia. Adicione música para começar"
    // queueElement.appendChild(listItem);
}


document.addEventListener('DOMContentLoaded', function () {
    initializePlayer();
    renderQueue();
    
    //Botão proxima musica
    document.getElementById("next-button").addEventListener("click",()=>{
        loadIndexVideo();
        renderQueue();
    })
    
});

// var player;
// function onYouTubeIframeAPIReady() {
//     player = new YT.Player('player', {
//     height: '390', // Adjust height as needed
//     width: '640',  // Adjust width as needed
//     videoId: 'zkhceLri90', // Replace with the actual video ID
//     events: {
//         'onReady': onPlayerReady,
//         'onStateChange': onPlayerStateChange
//     }
//     });
// }

// function onPlayerReady(event) {
//     event.target.playVideo(); // Optionally, autoplay the video when ready
// }

// function onPlayerStateChange(event) {
//     // You can add logic here to handle player state changes (e.g., playing, paused, ended)
// }
