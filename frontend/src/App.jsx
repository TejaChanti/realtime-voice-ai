import { useState, useEffect, useRef } from "react"

export default function App(){

  const [messages,setMessages] = useState([])
  const ws = useRef(null)

  useEffect(()=>{

    ws.current = new WebSocket("ws://localhost:8000/ws")

    ws.current.onmessage = (event) => {

      const data = JSON.parse(event.data)

      setMessages(prev => [
        ...prev,
        { from: "assistant", text: data.response }
      ])

      speak(data.response, data.language)

    }

  },[])

  const sendMessage = (text) => {

    ws.current.send(text)

    setMessages(prev => [
      ...prev,
      { from: "user", text }
    ])

  }

  const startVoice = () => {

    const recognition = new window.webkitSpeechRecognition()

    recognition.lang = "en-IN"
    recognition.continuous = false
    recognition.interimResults = false

    recognition.start()

    recognition.onresult = (event) => {

      const text = event.results[0][0].transcript
      sendMessage(text)

    }

  }

  const speak = (text, lang) => {

    const speech = new SpeechSynthesisUtterance(text)

    if(lang === "te")
      speech.lang = "te-IN"
    else if(lang === "hi")
      speech.lang = "hi-IN"
    else
      speech.lang = "en-US"

    window.speechSynthesis.speak(speech)

  }

  return(
    <div style={styles.container}>

      <h1>Realtime AI Voice Assistant</h1>

      <button onClick={startVoice} style={styles.btn}>
        🎤 Talk
      </button>

      <div style={styles.chat}>
        {messages.map((m,i)=>(
          <div key={i}>
            <b>{m.from}:</b> {m.text}
          </div>
        ))}
      </div>

    </div>
  )
}

const styles={
  container:{
    fontFamily:"Arial",
    textAlign:"center",
    marginTop:"50px"
  },
  btn:{
    padding:"12px 20px",
    fontSize:"18px",
    margin:"20px"
  },
  chat:{
    width:"400px",
    margin:"auto",
    textAlign:"left",
    border:"1px solid #ccc",
    padding:"20px"
  }
}