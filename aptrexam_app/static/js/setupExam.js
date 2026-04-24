//========================= Notification Toast Initialize ====================
// document.getElementById("liveToastBtn").onclick = function() {
//   var toastElList = [].slice.call(document.querySelectorAll('.toast'))
//   var toastList = toastElList.map(function(toastEl) {
//     return new bootstrap.Toast(toastEl)
//   })
//   toastList.forEach(toast => toast.show()) 
// }

//================== BOOTSTRAP JS TOAST INITIALIZATION ==============
const toastTrigger1 = document.getElementById('liveToastBtn1')
const toastLiveExample1 = document.getElementById('liveToast1')
if (toastTrigger1) {
    toastTrigger1.addEventListener('click', () => {
        const toast = new bootstrap.Toast(toastLiveExample1)

        toast.show()
  })
}

const toastTrigger2 = document.getElementById('liveToastBtn2')
const toastLiveExample2 = document.getElementById('liveToast2')
if (toastTrigger2) {
    toastTrigger2.addEventListener('click', () => {
        const toast = new bootstrap.Toast(toastLiveExample2)

        toast.show()
  })
}

const toastTrigger3 = document.getElementById('liveToastBtn3')
const toastLiveExample3 = document.getElementById('liveToast3')
if (toastTrigger3) {
    toastTrigger3.addEventListener('click', () => {
        const toast = new bootstrap.Toast(toastLiveExample3)

        toast.show()
  })
}

const toastTrigger4 = document.getElementById('liveToastBtn4')
const toastLiveExample4 = document.getElementById('liveToast4')
if (toastTrigger4) {
    toastTrigger4.addEventListener('click', () => {
        const toast = new bootstrap.Toast(toastLiveExample4)

        toast.show()
  })
}

const toastTrigger5 = document.getElementById('liveToastBtn5')
const toastLiveExample5 = document.getElementById('liveToast5')
if (toastTrigger5) {
    toastTrigger5.addEventListener('click', () => {
        const toast = new bootstrap.Toast(toastLiveExample5)

        toast.show()
  })
}

const toastTrigger6 = document.getElementById('liveToastBtn6')
const toastLiveExample6 = document.getElementById('liveToast6')
if (toastTrigger6) {
    toastTrigger6.addEventListener('click', () => {
        const toast = new bootstrap.Toast(toastLiveExample6)

        toast.show()
  })
}

const toastTrigger7 = document.getElementById('liveToastBtn7')
const toastLiveExample7 = document.getElementById('liveToast7')
if (toastTrigger7) {
    toastTrigger7.addEventListener('click', () => {
        const toast = new bootstrap.Toast(toastLiveExample7)

        toast.show()
  })
}

// =============== FORMATED DATE IN DD MM YYYY ============
const today = new Date();
const yyyy = today.getFullYear();
let mm = today.getMonth() + 1; // Months start at 0!
let dd = today.getDate();

if (dd < 10) dd = '0' + dd;
if (mm < 10) mm = '0' + mm;

const formattedToday = dd + '/' + mm + '/' + yyyy;

document.getElementById('examDate').innerHTML = formattedToday;


//================== COUNTDOWN TIME ========================
// The data/time we want to countdown to
var examStartTime = new Date("Oct 13, 2022 18:45:40").getTime();


// Run myfunc every second
var myfunc = setInterval(function() {
  
  var now = new Date().getTime();
  var timeLefttoStart = examStartTime - now;
  var examCompleted = new Date("Oct 15, 2022 15:45:00").getTime();
  var timeLefttoEnd = examCompleted - now;
    
// Calculating the days, hours, minutes and seconds left
//var days = Math.floor(timeLefttoStart / (1000 * 60 * 60 * 24));
var hours = Math.floor((timeLefttoStart % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
var minutes = Math.floor((timeLefttoStart % (1000 * 60 * 60)) / (1000 * 60));
var seconds = Math.floor((timeLefttoStart % (1000 * 60)) / 1000);
    
// Result is output to the specific element
//document.getElementById("days").innerHTML = days + "d ";
document.getElementById("hours").innerHTML = "Your exam will starts in " + hours + "h "; 
document.getElementById("mins").innerHTML = minutes + "m "; 
document.getElementById("secs").innerHTML = seconds + "s "; 
    
// Display the message when countdown is over
if (timeLefttoStart < 0) {
    clearInterval(myfunc);
    
    //document.getElementById("days").innerHTML = ""
    document.getElementById("hours").innerHTML = "" 
    document.getElementById("mins").innerHTML = ""
    document.getElementById("secs").innerHTML = ""
    document.getElementById("timeOver").innerHTML = "Your exam is started, please refresh the page";
}

}, 1000);




// ============= TEXT BLINK FUNCTION ===================
function blinktext() {
  var f = document.getElementById('announcement');
  setInterval(function() {
    f.style.visibility = (f.style.visibility == 'hidden' ? '' : 'hidden');
  }, 1000);
}
