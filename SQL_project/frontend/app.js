async function ping() {
  const q = document.getElementById("txt").value
  const r = await fetch(`/chat/${q}`)
  const d = await r.json()
  document.getElementById("ans").innerText = d.bot_reply
}
