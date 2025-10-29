const menu = document.getElementById('mobile-menu');
const navLinks = document.querySelector('.nav-links');

menu.addEventListener('click', () => {
  navLinks.classList.toggle('active');
});

const videoFrame = document.getElementById('video-frame');
const startBtn = document.getElementById('startBtn');
const stopBtn = document.getElementById('stopBtn');
const view_sect=document.getElementById('view')

startBtn.addEventListener('click', () => {
            videoFrame.src = "{% url 'webcam' %}";
            videoFrame.style.display = "block";
            location.reload();
        });

stopBtn.addEventListener('click', () => {
            videoFrame.src = "";
            videoFrame.style.display = "none";
            view_sect.style.display="none";
                  });