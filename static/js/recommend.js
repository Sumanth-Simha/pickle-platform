async function getRecommendations(){

const res = await fetch("/recommend/u101")
const data = await res.json()

let html=""

data.forEach(p=>{

html += `
<div class="card">

<h3>${p.name}</h3>
<p>Price: ₹${p.price}</p>

</div>
`

})

document.getElementById("recommendations").innerHTML = html

}