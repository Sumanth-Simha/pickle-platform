async function signup(){

const res = await fetch("/signup",{

method:"POST",
headers:{"Content-Type":"application/json"},

body:JSON.stringify({
name:document.getElementById("name").value,
email:document.getElementById("email").value,
password:document.getElementById("password").value
})

})

const data = await res.json()

alert(data.message)

}

async function login(){

const res = await fetch("/login",{

method:"POST",
headers:{"Content-Type":"application/json"},

body:JSON.stringify({
email:document.getElementById("email").value,
password:document.getElementById("password").value
})

})

const data = await res.json()

alert(data.message)

}
async function signup() {

    const name = document.getElementById("name").value
    const email = document.getElementById("email").value
    const password = document.getElementById("password").value

    const response = await fetch("/signup", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            name: name,
            email: email,
            password: password
        })

    })

    const data = await response.json()

    if(response.ok){

        alert("Account created successfully!")

        window.location.href = "/login_page"

    }
    else{

        alert(data.message)

    }

}