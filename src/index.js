import ReactDom from 'react-dom/client';
import React from 'react';
import { App } from './app';


const root = ReactDom.createRoot(document.getElementById("container"));
root.render(<App />)