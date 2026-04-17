import { createStore } from "redux";

const initialState = { data: [] };

function reducer(state = initialState, action) {
  switch (action.type) {
    case "ADD":
      return { ...state, data: [...state.data, action.payload] };
    default:
      return state;
  }
}

export const store = createStore(reducer);