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

//=================================== SIMPLE CODE ==============================
  // Create a new Li element
//   function createNewInput() {
//     let newInput = document.createElement("input");
//     newInput.classList.add('form-control');
//     newInput.setAttribute("id", "newInputValue")
//     myOl.appendChild( newInput ); 
//   }

// function myFunction() {

//     var x = document.getElementById("selectQtnBank").value;    
//     if(x === '1') {
//        document.getElementById("newelement").innerHTML = createNewInput();
//     } else {
//      document.getElementById("newInputValue").remove();
//     }
// }
// ================================= END OF SIMPLE CODE ========================

var myOl = document.querySelector("#newelement");
var select = document.querySelector("#selectQtnBank");

select.addEventListener("change", function(event){

  // Create a new Li element
  function newInput () {
  let newInput = document.createElement("input");
  newInput.classList.add('form-control');
  newInput.setAttribute("id", "newInputValue")
  myOl.appendChild( newInput ); 
}

  // Remove Input function
  function removeInput () {
    document.getElementById("newInputValue").remove();
}

let option;

  switch( event.target.value )
  {
      case "1":
          // Do stuff in case of the first option
          option = newInput();
          break;
          case "2":
          // Do stuff in case of the first option
          option = removeInput();
          break;
          case "3":
          // Do stuff in case of the first option
          option = removeInput();
          break;
  }


});


