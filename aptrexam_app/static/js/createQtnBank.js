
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


