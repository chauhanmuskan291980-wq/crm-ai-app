import React, { useRef, useEffect, useState } from "react";
import { useSelector, useDispatch } from "react-redux";
import axios from "axios";
import { updateField, addChatMessage } from "./store";

export default function LogInteractionScreen() {
  const dispatch = useDispatch();
  const { formData, chatHistory } = useSelector((state) => state.hcp);
  const [chatInput, setChatInput] = useState("");
  const chatEndRef = useRef(null);

  const scrollToBottom = () => chatEndRef.current?.scrollIntoView({ behavior: "smooth" });
  useEffect(() => { scrollToBottom(); }, [chatHistory]);

  const handleInputChange = (field, value) => {
    dispatch(updateField({ field, value }));
  };

  const handleSave = async () => {
    try {
      // Logic for saving to FastAPI backend [cite: 12]
      await axios.post("http://localhost:8000/log", formData);
      alert("Interaction Logged Successfully!");
    } catch (err) { console.error(err); }
  };

  const handleChat = async () => {
    if (!chatInput) return;

    dispatch(addChatMessage({ role: "user", text: chatInput }));
    const currentQuery = chatInput;
    setChatInput("");

    try {
      const res = await axios.post("http://localhost:8000/chat", {
        query: currentQuery,
      });

      const data = res.data;

      // Show message
      dispatch(
        addChatMessage({
          role: "bot",
          text: "Form auto-filled using AI 🚀",
        })
      );

      Object.keys(data).forEach((key) => {
        if (data[key] !== "" && data[key] !== null) {
          dispatch(updateField({ field: key, value: data[key] }));
        }
      });

    } catch (err) {
      dispatch(addChatMessage({
        role: "bot",
        text: "Error connecting to AI",
      }));
    }
  };

  return (
    <div style={styles.container}>
      {/* FORM SECTION (70%) */}
      <div style={styles.formContainer}>
        <h1 style={styles.title}>Log HCP Interaction</h1>
        <div style={styles.card}>
          <h3 style={styles.sectionHeader}>Interaction Details</h3>

          <div style={styles.row}>
            <div style={styles.col}>
              <label style={styles.label}>HCP Name</label>
              <input
                style={styles.input}
                placeholder="Search or select HCP..."
                value={formData.hcpName}
                onChange={(e) => handleInputChange("hcpName", e.target.value)}
              />
            </div>
            <div style={styles.col}>
              <label style={styles.label}>Interaction Type</label>
              <select
                style={styles.input}
                value={formData.interactionType}
                onChange={(e) => handleInputChange("interactionType", e.target.value)}
              >
                <option>Meeting</option>
                <option>Call</option>
                <option>Email</option>
              </select>
            </div>
          </div>

          <div style={styles.row}>
            <div style={styles.col}>
              <label style={styles.label}>Date</label>
              <input type="date" style={styles.input} value={formData.date} onChange={(e) => handleInputChange("date", e.target.value)} />
            </div>
            <div style={styles.col}>
              <label style={styles.label}>Time</label>
              <input type="time" style={styles.input} value={formData.time} onChange={(e) => handleInputChange("time", e.target.value)} />
            </div>
          </div>

          <label style={styles.label}>Attendees</label>
          <input style={styles.input} placeholder="Enter names or search..." value={formData.attendees} onChange={(e) => handleInputChange("attendees", e.target.value)} />

          <label style={styles.label}>Topics Discussed</label>
          <textarea style={{ ...styles.input, height: '80px' }} placeholder="Enter key discussion points..." value={formData.topics} onChange={(e) => handleInputChange("topics", e.target.value)} />

          <button style={styles.voiceBtn}>🎙️ Summarize from Voice Note (Requires Consent)</button>

          <h3 style={styles.sectionHeader}>Materials & Samples</h3>
          <div style={styles.row}>
            <button style={styles.secondaryBtn}>Search/Add Materials</button>
            <button style={styles.secondaryBtn}>Add Sample</button>
          </div>

          <label style={styles.label}>Observed/Inferred HCP Sentiment</label>
          <div style={styles.sentimentRow}>
            {["Positive", "Neutral", "Negative"].map(s => (
              <label key={s} style={{ marginRight: '15px' }}>
                <input type="radio" name="sentiment" checked={formData.sentiment === s} onChange={() => handleInputChange("sentiment", s)} /> {s}
              </label>
            ))}
          </div>

          <label style={styles.label}>Outcomes</label>
          <textarea style={{ ...styles.input, height: '60px' }} placeholder="Key outcomes or agreements..." value={formData.outcomes} onChange={(e) => handleInputChange("outcomes", e.target.value)} />

          <label style={styles.label}>Follow-up Actions</label>
          <textarea style={{ ...styles.input, height: '60px' }} placeholder="Enter next steps..." value={formData.followUps} onChange={(e) => handleInputChange("followUps", e.target.value)} />

          <div style={styles.suggestedBox}>
            <p style={{ fontSize: '12px', fontWeight: 'bold', margin: '0 0 5px 0' }}>AI Suggested Follow-ups:</p>
            <ul style={{ fontSize: '12px', paddingLeft: '20px', margin: 0 }}>
              <li>Schedule follow-up meeting in 2 weeks</li>
              <li>Send clinical brochure via email</li>
            </ul>
          </div>

          <button onClick={handleSave} style={styles.saveBtn}>Log Interaction</button>
        </div>
      </div>

      {/* CHAT SECTION (30%) */}
      <div style={styles.chatContainer}>
        <div style={styles.chatHeader}>
          <span style={{ fontSize: '14px', fontWeight: 'bold' }}>✨ AI Assistant</span>
          <small style={{ display: 'block', fontSize: '11px', opacity: 0.7 }}>Log Interaction via Chat</small>
        </div>
        <div style={styles.chatBox}>
          {chatHistory.map((m, i) => (
            <div key={i} style={m.role === 'user' ? styles.userMsg : styles.botMsg}>{m.text}</div>
          ))}
          <div ref={chatEndRef} />
        </div>
        <div style={styles.chatInputRow}>
          <input
            style={styles.chatInput}
            placeholder="Describe interaction..."
            value={chatInput}
            onChange={(e) => setChatInput(e.target.value)}
            onKeyPress={(e) => e.key === 'Enter' && handleChat()}
          />
          <button onClick={handleChat} style={styles.sendBtn}>Log</button>
        </div>
      </div>
    </div>
  );
}

const styles = {
  container: { display: 'flex', minHeight: '100vh', backgroundColor: '#f4f7f9' },
  formContainer: { flex: 7, padding: '30px 50px' },
  chatContainer: { flex: 3, backgroundColor: '#fff', borderLeft: '1px solid #e0e6ed', display: 'flex', flexDirection: 'column', height: '100vh', position: 'sticky', top: 0 },
  title: { fontSize: '24px', fontWeight: '700', marginBottom: '20px', color: '#2c3e50' },
  card: { backgroundColor: '#fff', padding: '25px', borderRadius: '12px', boxShadow: '0 4px 20px rgba(0,0,0,0.05)' },
  sectionHeader: { fontSize: '16px', borderBottom: '1px solid #eee', paddingBottom: '8px', marginBottom: '15px', color: '#34495e' },
  row: { display: 'flex', gap: '20px', marginBottom: '15px' },
  col: { flex: 1 },
  label: { display: 'block', fontSize: '12px', fontWeight: '600', marginBottom: '5px', color: '#7f8c8d' },
  input: { width: '100%', padding: '10px', borderRadius: '6px', border: '1px solid #dcdfe6', boxSizing: 'border-box', outline: 'none', fontSize: '14px' },
  voiceBtn: { width: '100%', padding: '10px', border: '1px dashed #409eff', backgroundColor: '#ecf5ff', color: '#409eff', borderRadius: '6px', cursor: 'pointer', marginBottom: '20px' },
  secondaryBtn: { padding: '8px 15px', border: '1px solid #dcdfe6', background: '#fff', borderRadius: '4px', fontSize: '12px', cursor: 'pointer' },
  sentimentRow: { marginBottom: '20px', fontSize: '14px' },
  suggestedBox: { backgroundColor: '#fdf6ec', padding: '12px', borderRadius: '6px', color: '#e6a23c', marginBottom: '20px' },
  saveBtn: { backgroundColor: '#2c3e50', color: '#fff', padding: '12px 30px', border: 'none', borderRadius: '6px', fontWeight: '600', cursor: 'pointer' },
  chatHeader: { padding: '20px', borderBottom: '1px solid #eee' },
  chatBox: { flex: 1, overflowY: 'auto', padding: '20px', backgroundColor: '#fafbfc' },
  userMsg: { alignSelf: 'flex-end', backgroundColor: '#2c3e50', color: '#fff', padding: '10px', borderRadius: '12px 12px 0 12px', marginBottom: '10px', maxWidth: '80%', fontSize: '13px' },
  botMsg: { alignSelf: 'flex-start', backgroundColor: '#fff', border: '1px solid #eee', padding: '10px', borderRadius: '12px 12px 12px 0', marginBottom: '10px', maxWidth: '80%', fontSize: '13px' },
  chatInputRow: { padding: '20px', borderTop: '1px solid #eee', display: 'flex', gap: '10px' },
  chatInput: { flex: 1, padding: '10px', borderRadius: '6px', border: '1px solid #eee', outline: 'none' },
  sendBtn: { backgroundColor: '#2c3e50', color: '#fff', border: 'none', padding: '0 15px', borderRadius: '6px', cursor: 'pointer' }
};