const sendbtn = document.getElementById("btn");
const inputmsg = document.getElementById("text");
const chatbox = document.querySelector(".chat-container");


function hello(text,hii) {
    const msgbox = document.createElement("div");
    msgbox.classList.add("msg", hii);
    msgbox.textContent = text;
    chatbox.appendChild(msgbox);

}

function send() {
    const msg = inputmsg.value.trim();

    if (msg === "") return;

    hello(msg, "hii");

    aires(msg);

    inputmsg.value = "";
}


inputmsg.addEventListener("keypress",function(e) {
    if (e.key === "Enter") {
        send();

    } 

});
sendbtn.addEventListener("click", send);


async function aires(msg) {
    const response = await fetch("http://127.0.0.1:8000", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"

        },

        body: JSON.stringify({

            message: msg
        })
    });
    
    const data = await response.json();
    
   hello(data.response, "hap");
}




