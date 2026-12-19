const sendbtn = document.getElementById("btn");
const inputmsg = document.getElementById("text");
const chatbox = document.querySelector(".chat-container");
const greet = document.getElementById("hui");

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

    inputmsg.value = "";
}


text.addEventListener("keypress",function(e) {
    if (e.key === "Enter") {
        send();
    } 

}) 
document.querySelector(".chat").addEventListener("mousedown", (event) => {
    if (event.button === 0 && event.target === sendbtn) {
        send()
    }
});

