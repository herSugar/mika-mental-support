// frontend/src/App.tsx
import React from 'react';
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider } from './contexts/AuthContext';
import { Login } from './components/Auth/Login';
import { Register } from './components/Auth/Register';
import { ChatInterface } from './components/Chat/ChatInterface';
import { Layout } from './components/Layout/Layout';
import { ROUTES } from './utils/constants';

function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
        <Routes>
          <Route path={ROUTES.LOGIN} element={<Login />} />
          <Route path={ROUTES.REGISTER} element={<Register />} />
          <Route
            path={ROUTES.CHAT}
            element={
              <Layout>
                <ChatInterface />
              </Layout>
            }
          />
          <Route path={ROUTES.HOME} element={<Navigate to={ROUTES.CHAT} />} />
        </Routes>
      </BrowserRouter>
    </AuthProvider>
  );
}

export default App;