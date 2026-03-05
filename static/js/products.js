async function loadProducts(){

const res = await fetch("/products")
const data = await res.json()

let html=""

data.forEach(p=>{

html += `
<div class="card">

<h3>${p.name}</h3>
<p>Price: ₹${p.price}</p>
<p>Stock: ${p.stock}</p>

<button onclick="order('${p.product_id}')">
Order
</button>

</div>
`

})

document.getElementById("products").innerHTML = html

}

async function order(id){

const res = await fetch("/order",{
method:"POST",
headers:{"Content-Type":"application/json"},
body:JSON.stringify({
user_id:"u101",
product_id:id,
quantity:1
})
})

const data = await res.json()

alert(data.message)

loadProducts()

}

loadProducts()