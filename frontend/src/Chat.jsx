import { useState } from "react";
import { sendMessage } from "./api";

export default function Chat() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");

  const send = async () => {
    if (!input) return;

    setMessages([...messages, { user: input }]);
    const res = await sendMessage(input);

    setMessages(m => [...m, { bot: res.answer }]);
    setInput("");
  };

  return (
    <div>
      <h2>UOK SmartAssist</h2>
      {messages.map((m, i) => (
        <p key={i}>{m.user || m.bot}</p>
      ))}
      <input value={input} onChange={e => setInput(e.target.value)} />
      <button onClick={send}>Send</button>
    </div>
  );
}
