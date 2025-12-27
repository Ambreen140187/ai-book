// website/src/config/api.js
const API_BASE_URL = process.env.NODE_ENV === 'production'
  ? 'https://your-vercel-project.vercel.app/api'  // Replace with your actual Vercel URL
  : 'http://localhost:5000/api';  // For local development with backend

export const API_ROUTES = {
  AUTH: {
    REGISTER: `${API_BASE_URL}/auth/register`,
    LOGIN: `${API_BASE_URL}/auth/login`,
    PROFILE: `${API_BASE_URL}/auth/profile`,
  }
};

export default API_BASE_URL;