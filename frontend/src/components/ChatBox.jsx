import { useState } from "react";
import API from "../services/api";

function ChatBox() {

  const [question, setQuestion] = useState("");

  const [response, setResponse] = useState("");

  const [loading, setLoading] = useState(false);

  async function askAI() {

    if (!question.trim()) return;

    try {

      setLoading(true);

      const res = await API.post(
        "/chat",
        {
          question: question
        }
      );

      setResponse(
        res.data.response
      );

    } catch (error) {

      console.error(error);

      setResponse(
        "Error connecting to backend"
      );

    } finally {

      setLoading(false);
    }
  }

  return (
    <div style={styles.container}>

      <h1 style={styles.heading}>
        Secure AI Insights Assistant
      </h1>

      <textarea
        style={styles.textarea}
        rows="6"
        placeholder="Ask business questions..."
        value={question}
        onChange={(e) =>
          setQuestion(e.target.value)
        }
      />

      <button
        style={styles.button}
        onClick={askAI}
      >
        Ask AI
      </button>

      <div style={styles.responseBox}>

        <h2>AI Response</h2>

        {
          loading
          ? <p>Loading...</p>
          : <p>{response}</p>
        }

      </div>

    </div>
  );
}

const styles = {

  container: {
    maxWidth: "900px",
    margin: "40px auto",
    padding: "20px",
    fontFamily: "Arial"
  },

  heading: {
    marginBottom: "20px"
  },

  textarea: {
    width: "100%",
    padding: "12px",
    fontSize: "16px",
    borderRadius: "8px",
    border: "1px solid #ccc"
  },

  button: {
    marginTop: "15px",
    padding: "12px 24px",
    backgroundColor: "#2563eb",
    color: "white",
    border: "none",
    borderRadius: "8px",
    cursor: "pointer",
    fontSize: "16px"
  },

  responseBox: {
    marginTop: "30px",
    padding: "20px",
    border: "1px solid #ddd",
    borderRadius: "10px",
    backgroundColor: "#f9f9f9"
  }
};

export default ChatBox;