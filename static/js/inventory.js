async function loadInventory(){

const res = await fetch("/inventory")
const data = await res.json()

let html = "<tr><th>Product</th><th>Stock</th></tr>"

data.inventory.forEach(p=>{

html += `
<tr>
<td>${p.name}</td>
<td>${p.stock}</td>
</tr>
`

})

document.getElementById("inventory").innerHTML = html

}

loadInventory()