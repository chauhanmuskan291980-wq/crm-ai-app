import { configureStore, createSlice } from '@reduxjs/toolkit';

const hcpSlice = createSlice({
  name: 'hcp',
  initialState: {
    formData: {
      hcpName: "",
      interactionType: "Meeting",
      date: "2025-04-19",
      time: "19:36",
      attendees: "",
      topics: "",
      sentiment: "Neutral",
      outcomes: "",
      followUps: ""
    },
    chatHistory: [{ role: "bot", text: "Hello! Log interaction details here or ask for help." }]
  },
  reducers: {
    updateField: (state, action) => {
      state.formData[action.payload.field] = action.payload.value;
    },
    addChatMessage: (state, action) => {
      state.chatHistory.push(action.payload);
    },
    resetForm: (state) => {
      state.formData = { ...state.initialState.formData };
    }
  }
});

export const { updateField, addChatMessage, resetForm } = hcpSlice.actions;
export const store = configureStore({ reducer: { hcp: hcpSlice.reducer } });