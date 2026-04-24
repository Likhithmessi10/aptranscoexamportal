function examName() {
    document.getElementById("examName").style.display = "";
}

function addSubject() {
    document.getElementById("examSubjects").style.display = "";
}



function fun() {

    var div1 = document.createElement("div");
    div1.setAttribute('id', 'div1');
    div1.classList.add('col-sm-12');
    div1.classList.add('mt-3');

    document.getElementById("newelement").appendChild(div1);

    var label1 = document.createElement("label");
    var input1 = document.createElement("input");
    label1.innerHTML = "Question";
    input1.classList.add('form-control');
    document.getElementById("div1").appendChild(label1);
    document.getElementById("div1").appendChild(input1);


    //2nd row

    var div2 = document.createElement("div");
    div2.setAttribute('id', 'div2');
    div2.classList.add('col-sm-2');
    div2.classList.add('mt-3');
    document.getElementById("questionPaper").appendChild(div2);

    var label2 = document.createElement("label");
    var input2 = document.createElement("input");

    label2.innerHTML = "Option 1";
    input2.classList.add('form-control');

    document.getElementById("div2").appendChild(label2);
    document.getElementById("div2").appendChild(input2);

    //2nd row option 2

var div3 = document.createElement("div");
div3.setAttribute('id', 'div3');
div3.classList.add('col-sm-2');
div3.classList.add('mt-3');
document.getElementById("questionPaper").appendChild(div3);

var label3 = document.createElement("label");
var input3 = document.createElement("input");

label3.innerHTML = "Option 2";
input3.classList.add('form-control');

document.getElementById("div3").appendChild(label3);
document.getElementById("div3").appendChild(input3);

}


// ================= radio button toggle ================

$('.radio').change(function() {
    $('.radio').not(this).prop('checked', false);
  });

//================ DATE TIME PICKER ===============
$('#timeInput').datetimepicker({
    format: 'HH:mm'
});

