import React from "react";
import { Provider } from "react-redux";
import { store } from "./store"; // Ensure this path matches your store file
import LogInteractionScreen from "./LogInteractionScreen";

function App() {
  return (
    /* The Provider is required to use Redux for state management  */
    <Provider store={store}>
      <div className="App">
        <LogInteractionScreen />
      </div>
    </Provider>
  );
}

export default App;