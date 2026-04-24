let dragging = 0,
  body = document.body,
  target = document.getElementById('dragbar');

function clearJSEvents() {
  dragging = 0;
  body.removeEventListener("mousemove", resize);
  body.classList.remove('resizing');
}

function resize(e) {
  if (e.pageX > 900 || e.pageX < 50) {
    return;
  }
  body.style.setProperty("--left-width", e.pageX + 'px');
}

target.onmousedown = function(e) {
  e.preventDefault();
  dragging = 1;
  body.addEventListener('mousemove', resize);
  body.classList.add('resizing');
};

document.onmouseup = function() {
  dragging ? clearJSEvents() : '';
};

//=========================COLLAPSABLE SIDE BAR ==========================
function openNav() {
  body.style.setProperty("--left-width", 40 + 'px');
  document.getElementById("sidebar").style.transition = "0.3s";
  document.getElementById("main").style.transition = "0.5s";
  document.getElementById("addModule").style.display = "none";
  document.getElementById("expandSR").style.display = "none";
  document.getElementById("collapseSR").style.display = "";
}

function closeNav() {
  body.style.setProperty("--left-width", 40 + '%');
  document.getElementById("sidebar").style.transition = "0.3s";
  document.getElementById("main").style.transition = "0.5s";
  document.getElementById("addModule").style.display = "";
  document.getElementById("expandSR").style.display = "";
  document.getElementById("collapseSR").style.display = "none";
}