const cadreform = document.getElementById("cadreform")
const ajoutfourn = document.getElementById("ajoutfourn")
const fermerform = document.getElementById("fermerform")

ajoutfourn.addEventListener("click",()=>{

    cadreform.classList.remove("hidden")
    cadreform.classList.add("flex")
})

fermerform.addEventListener("click",()=>{

    cadreform.classList.remove("flex")
    cadreform.classList.add("hidden")

})

cadreform.addEventListener("click",(e)=>{

    if (e.target === cadreform){

        cadreform.classList.remove("flex")
        cadreform.classList.add("hidden")

    }

})